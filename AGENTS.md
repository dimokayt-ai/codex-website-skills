# Website creation workflow

When the user asks to build a website, including a site based on a VK community, follow this workflow. Respond in the user's language. Follow the user's explicit scope and project instructions. For unrelated tasks, use the normal workflow.

## 1. Inspect and collect
- Read existing project instructions, source files, design tokens and available assets first.
- Identify the supplied community URL, audience, purpose, desired actions and any explicit requirements.
- For VK, inspect publicly accessible community pages, description, contacts, pinned posts, relevant recent posts, albums, photos, videos and linked pages. Review all accessible relevant photos, including album contents and pagination where feasible. Inspect the images visually when tools allow.
- Record source URLs, dates, factual details, image dimensions, relevance and usage rights in an asset inventory. Distinguish confirmed facts from assumptions. Select the strongest relevant images for the site and preserve originals.
- If VK requires login or blocks access, use authorized available sources or ask for an export or uploads. State what could not be inspected. Never invent prices, contacts, testimonials, statistics or claims.
- Use only material authorized for the site. Avoid exposing private personal information. If reuse rights are unclear, flag the asset and use a clearly marked placeholder or request permission.
- Ask only for missing information that materially affects the result. Otherwise proceed with stated assumptions.

## 2. Establish the direction
- Read the installed `hallmark` skill and use it first for a new site. Inspect its referenced files as needed. For an existing design, preserve it unless the user requests redesign.
- Define the page structure, navigation, primary action, visual direction, typography, palette, spacing and image treatment using the actual community identity.
- Consult `frontend-design` for composition and distinctive typography. Create a brief and asset mapping before implementation.
- Respect explicit user preferences and existing brand guidelines. Do not force multiple competing design directions.

## 3. Build
- Implement responsive pages using the project's existing stack where available. Build the main screen first, then the remaining sections.
- Use real approved images, optimized for web, with appropriate crops, alt text and responsive sizes. Include a gallery when useful.
- Include verified contact links and working navigation. Make forms functional when requested and supported. Never imply a submission succeeded without delivery.
- Use `motion-design` for purposeful transitions and interaction feedback. Support reduced motion and keyboard navigation.

## 4. Review
- Use `unslop` to remove generic visual patterns and polish the implemented interface without changing verified content.
- Use `impeccable` for a final usability, accessibility and responsive review. Follow the skill's relevant instructions.
- Run the available build and tests. Open the site in a browser when possible and inspect desktop and mobile layouts, images, text overflow, navigation, links and interactions. Fix issues and recheck.
- Run Hallmark's available lint checks when applicable. Document any checks that could not run.

## 5. Deliver
- Provide the site or its local path, run instructions, verification results and any missing materials or unresolved access limitations.
- Publish only when the user requests publication or the chosen workflow explicitly requires it within the authorized scope.
- Keep the asset inventory and design decisions with the project so future edits can reuse them.