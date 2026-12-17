# GSAP Engineering

Use GSAP when coordinated timelines, interactive sequences, SVG/DOM choreography, or precise scroll-linked progress materially help the experience. Prefer CSS transitions/keyframes for simple state changes. Consider [native CSS scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations) for simple scroll/view progress effects only when their behavior and browser support meet the project's targets. Preserve the project's existing animation stack; do not add GSAP solely to make an interface feel polished.

## Build for the experience

- Keep essential content visible and usable without JavaScript. Avoid hiding primary content in an initial animation state that can remain if scripts fail.
- Prefer `transform` and `opacity` for frequently updated motion. Animate layout properties only when the effect requires it, then profile on representative devices. Avoid permanent `will-change`; use it only after measurement.
- Use timelines to express sequence and labels; keep a single clear owner for each animated property. Scope selectors to the component or section being animated.
- Use `ScrollTrigger` for progress-linked animation, pinning, or precise scroll boundaries. For a one-time reveal, prefer CSS or `IntersectionObserver` when that meets the need. Do not hijack native scrolling.
- Create triggers in document order, avoid animating the pinned element itself, and use `gsap.matchMedia()` for responsive or preference-specific setups. `ScrollTrigger.matchMedia()` is deprecated in favor of `gsap.matchMedia()`. Refresh measurements after material asynchronous layout changes, not on every frame.
- Honor `prefers-reduced-motion`: remove or substantially reduce non-essential movement and pinning while keeping all content and actions available. Test both preference states and narrow viewports.

## Framework lifecycle

- In React, use the official [`@gsap/react` `useGSAP()` hook](https://gsap.com/resources/React/) for scoped setup and cleanup. Animations created later by event handlers or timers need `contextSafe()`; remove manually attached listeners during cleanup. Use `revertOnUpdate` when dependencies should rebuild the animation.
- In other frameworks or vanilla JavaScript, use `gsap.context()` or `gsap.matchMedia()` to scope animations and revert them when the component/view is removed or the media query stops matching.
- Register only the plugins used by the feature, and clean up observers, listeners, timers, and non-GSAP resources alongside animations.

## Review and validation

Check the installed GSAP version and its current API documentation before relying on version-specific methods or plugins. During development, use ScrollTrigger markers to inspect start/end positions, then disable them for delivery. Verify resize, route/component teardown and remount, reduced motion, keyboard access, content when JavaScript is unavailable, console output, and scroll behavior. Profile before optimizing; report device and runtime limits.

Official references:

- [GSAP React guide](https://gsap.com/resources/React/)
- [`gsap.matchMedia()`](https://gsap.com/docs/v3/GSAP/gsap.matchMedia/)
- [`gsap.context()`](https://gsap.com/docs/v3/GSAP/gsap.context/)
- [ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [CSS scroll-driven animations and compatibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations)
