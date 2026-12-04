# Technical accessibility review

Start from the [accessibility statement](../ACCESSIBILITY.md), then record the browser, platform, viewport and checked interaction for each finding.

## Structure and reading

The document language is English. The main landmark encloses the hero and values. The footer is a sibling so readers can distinguish page content from publisher information. The desktop flex row preserves source order. The heading order is `h1` for the hero, `h2` for the values introduction and `h3` for each value.

## Images and navigation

The hero description identifies the people pictured using visible information. The value symbols have empty alt attributes because the adjacent headings identify the sections. Use the accessibility tree in browser DevTools to ensure those symbols do not add redundant announcements.

The **Our Values** link can be activated with Enter and sends keyboard focus to the destination. Check for a visible focus indicator under keyboard input. The footer links use descriptive text and browser-native navigation.

## Contrast, zoom and motion

| Scenario | How to test |
| --- | --- |
| Contrast | Measure computed foreground and background. Account for 0.8 opacity on light-weight text. |
| Keyboard | Press Tab and Shift+Tab from a freshly loaded page. Check focus visibility and sequence. |
| Zoom and reflow | Increase zoom and repeat narrow-width testing without assuming device-pixel equality. |
| Screen reader | Read by landmark and by heading, then read continuously through the values. |
| Reduced motion | Enable the OS preference and confirm that the page presents its static content. |

There is no app-defined animation, sticky navigation or custom focus script. If adding any in the future, include a keyboard and reduced-motion test for it. See [Testing](testing.md) for the axe scope and command.
