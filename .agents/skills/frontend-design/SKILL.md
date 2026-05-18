---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or when styling/beautifying any web UI). Generates creative, polished code and UI design that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Design Thinking

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.

---

## AcademyHub Mobile Design Requirements

*For React Native mobile development in @academyhub-mobile/, follow these additional rules alongside the general frontend aesthetics guidelines above.*

### Elevated MD3 Design System (MANDATORY for Mobile)

All mobile UI in AcademyHub follows **Material Design 3 elevated patterns**. Never use flat design—all containers must have proper elevation.

#### Surface + TouchableRipple Pattern (CRITICAL)

```typescript
// ✅ CORRECT - Elevated list item with proper pattern
<Surface elevation={1} style={styles.itemSurface}>
  <TouchableRipple borderless onPress={handlePress} style={styles.touchable}>
    <View style={styles.content}>
      {/* List item content */}
    </View>
  </TouchableRipple>
</Surface>

// Styles:
itemSurface: {
  borderRadius: borderRadius.md,
  overflow: 'hidden',
  marginBottom: spacing.xs,
}
```

#### StandardCard Pattern (elevation=4)

```typescript
// ✅ CORRECT - Always use StandardCard for primary content containers
import { StandardCard } from '@features/_global/components/StandardCard';

<StandardCard 
  title="Section Title" 
  subtitle="Description" 
  elevation={4}
>
  {children}
</StandardCard>
```

#### StandardListItem Pattern (elevation=1)

```typescript
// ✅ CORRECT - Always use StandardListItem for list entries
import { StandardListItem } from '@features/_global/components/StandardListItem';

<StandardListItem 
  title={item.title}
  subtitle={item.subtitle}
  elevation={1}
  onPress={handlePress}
/>
```

### Design Token Enforcement (CRITICAL for Mobile)

**NEVER hardcode colors, spacing, or typography values.** Always use design tokens from `@core/styles`.

```typescript
// ✅ CORRECT - Using design tokens exclusively
import { colors, spacing, fontSizes, borderRadius } from '@core/styles';

const styles = StyleSheet.create({
  container: {
    padding: spacing.md,
    backgroundColor: colors.surface,
    fontSize: fontSizes.md,
    borderRadius: borderRadius.md,
  },
});

// ❌ WRONG - Hardcoded values
const badStyles = {
  padding: 16,              // ❌ Hardcoded
  backgroundColor: '#FFFFFF', // ❌ Hardcoded
  fontSize: 14,             // ❌ Hardcoded
};
```

### Image Loading (CRITICAL for Mobile)

**ALWAYS use the global Image wrapper.** Never use raw Image from react-native or NitroImage directly.

```typescript
// ✅ CORRECT - Use global Image wrapper
import { Image } from '@features/_global/components/image';

<Image 
  source={{ uri: 'https://example.com/image.jpg' }}
  style={{ width: 200, height: 200 }}
  resizeMode="cover"
/>
```

### FlashList for Lists (MANDATORY)

For mobile performance, always use FlashList instead of FlatList:

```typescript
// ✅ CORRECT - FlashList with estimatedItemSize
import { FlashList } from '@shopify/flash-list';

<FlashList
  data={items}
  renderItem={renderItem}
  estimatedItemSize={80}  // MANDATORY - prevents layout thrashing
  onEndReached={onLoadMore}
  keyExtractor={(item) => item.id.toString()}
/>
```

### Typography & Spacing (Compact Layout)

Mobile uses compact, information-dense layouts:
- Screen edge padding: always `spacing.md` (24px)
- Form field spacing: `gap: spacing.sm` (16px) between fields

### Mobile Input Components

For consistent UI, always use global input components:
- `@features/_global/components/input-camera` - Camera/gallery input
- `@features/_global/components/input-select-radio-bottom-sheet` - Radio selections
- `@features/_global/components/form-layout` - Form screens
- `@features/_global/components/base-layout` - Basic screen structure

### WebView for Mobile

For WebView functionality, use the global wrapper:
```typescript
import { WebView } from '@features/_global/components/webview';

<WebView
  source={{ uri: 'https://example.com' }}
  useCase="external-url"
  style={{ flex: 1 }}
/>
```

---

## Web Design Guidelines

*The original frontend design best practices above apply primarily to web development. Maintain the bold aesthetic choices, distinctive typography, and creative visual effects for web interfaces while following mobile-specific rules when working on the AcademyHub mobile app.*
