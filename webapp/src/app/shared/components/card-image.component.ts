import { Component, computed, input } from '@angular/core';
import { EnrichedCard } from '../../core/models/card.models';

const BATTLEFIELD_TYPE = 'battlefield';

/**
 * The one component every card image renders through — Set Browser, Card Database, Collection
 * Explorer's table thumbnails, and the card detail modal all use this instead of a plain
 * `<img>`, so the owned/unowned dimming and the battlefield-rotation trick only have to be
 * written once and automatically apply everywhere.
 *
 * Important: the `group-hover:` classes used in the template only work because every place
 * that uses this component wraps it in an element with `class="group"` (a plain Tailwind
 * convention, nothing Angular-specific) — hovering over THAT ancestor is what triggers the
 * "reveal true colours" effect on an otherwise-faded unowned card.
 */
@Component({
  selector: 'app-card-image',
  templateUrl: './card-image.component.html',
})
export class CardImageComponent {
  readonly card = input.required<EnrichedCard>();
  readonly owned = input(false);

  /** Fallback shown instead of an <img> when a card has no cardImageUrl — e.g. "Blazing Scorcher" -> "BS". */
  protected readonly initials = computed(() =>
    this.card()
      .cardName.split(/\s+/) // split on any run of whitespace
      .map((word) => word[0]) // first letter of each word
      .slice(0, 3) // cap at 3 letters so long names don't overflow the little badge
      .join('')
      .toUpperCase()
  );

  /** Battlefield art is shot landscape even though the printed card (and our grid slot) is portrait. */
  protected readonly isBattlefield = computed(() => this.card().typeName.toLowerCase() === BATTLEFIELD_TYPE);

  /**
   * Rotating a landscape image 90deg to fill a 5:7 portrait box: pre-rotation, the element needs
   * width = 100% of the box's HEIGHT and height = 100% of the box's WIDTH, so that after the 90°
   * turn its footprint swaps back to exactly match the box (width<->height swap on rotation).
   * Since the box's own aspect is fixed at 5:7, "100% of box height" expressed as a percentage of
   * the box's OWN width is 7/5 = 140%, and "100% of box width" expressed as a percentage of the
   * box's own height is 5/7 ≈ 71.4% — that's an exact geometric fit with zero forced crop beyond
   * object-cover's normal per-image cropping, unlike a hand-tuned buffer which biases the crop
   * unevenly if the source image's real aspect doesn't match the assumption exactly.
   *
   * `max-w-none` is required here: Tailwind's Preflight reset applies `max-width: 100%` to every
   * <img> by default (sensible for normal responsive images), which silently clamps this box's
   * intentional 140%-of-parent width back down to 100% unless explicitly overridden.
   */
  protected readonly imageSizingClass = computed(() =>
    this.isBattlefield()
      ? 'absolute left-1/2 top-1/2 h-[71.4%] w-[140%] max-w-none -translate-x-1/2 -translate-y-1/2 rotate-90 object-cover'
      : 'h-full w-full object-cover'
  );

  /** Unowned cards render slightly faded + desaturated; hovering the ancestor `.group` reveals the real artwork. */
  protected readonly dimmingClass = computed(() =>
    this.owned() ? '' : 'opacity-80 grayscale group-hover:opacity-100 group-hover:grayscale-0'
  );
}
