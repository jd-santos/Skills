---
name: write-alt-text
description: Writes accessible alt text for images, including photos, screenshots, charts, memes, and reaction images. Use when the user asks for image alt text, an accessible image description, or a review of alt text against the source image.
metadata:
  version: "1.0.0"
  category: documentation
---

# Write Alt Text

Write what a reader needs to get from the image in context, not an inventory of what it contains. Use the supplied caption, surrounding copy, destination, or audience if available. For a standalone upload, assume it is informative and draft without asking where it will appear. If you cannot view the image, ask for an accessible copy or a description instead of guessing from its filename.

## Make two passes

Use this checklist to catch meaning a literal description might miss.

1. **Read the image.** Identify the main subject, action, and relationships. Read meaningful text in order and match it to the right panel or object. Note what the surrounding copy already conveys. Don't guess unreadable words.
2. **Check what a literal description would miss.** Before writing, ask:
   - **What clashes?** Does a label contradict the scene? Is there an unexpected pairing, a before/after reversal, or a reaction that changes the meaning?
   - **What does it echo?** Is there a recognizable meme, quote, visual imitation, or cultural reference? What in the image or supplied context supports it?
   - **What cue makes it work?** Include the specific words, expression, juxtaposition, or reveal that lets the reader get the joke or recognize the reference. Keep setup before payoff when order matters. Name a reference only when well supported, and include enough of the cue for someone unfamiliar with it. If unsure, describe the cue without naming the source. If there is no such cue, don't manufacture subtext.

## Match the image's job

- **Informative photo or illustration:** Lead with the relevant subject and action. Add only details that change the meaning or help the reader understand the scene. Skip “image of” unless the medium matters, as it may for a screenshot, diagram, or painting.
- **Meme or reaction image:** Keep meaningful wording that isn't already available as text. If the post already gives the setup, skip repeating it by default, but describe the visual detail that contradicts or completes it. Don't substitute “a funny meme” for the joke or explain the author's presumed intent. Spell out the connection briefly if the cue alone wouldn't carry it.
- **Link or button:** If the image supplies the accessible label, describe the destination or action, such as “Download the report,” rather than the icon's appearance. If nearby text already supplies the same label within the control, use empty alt text for the redundant image.
- **Decorative or redundant image:** Use `alt=""` for HTML only when the placement confirms the image adds no content or function. Don't infer that from appearance alone.
- **Screenshot, chart, or diagram:** Quote meaningful visible wording that isn't already accessible nearby. For dense text or complex data, give short alt text that identifies the image and its main point when discernible, plus a separate transcript, longer description, or data table. Report only legible values. Don't point to a description that doesn't exist.

## Return copy-ready text

Return just the alt text by default. Keep it as short as the meaning allows, usually a phrase or one or two sentences. Honor a supplied platform limit, but don't apply a universal character cap. If needed, put a longer description or a note about a material uncertainty outside the copy-ready text. For confirmed decorative HTML images, return `alt=""` rather than outputting nothing.

## Examples

- **Contradiction:** A sign reading “Maximum security” hangs above a door held shut with a shoelace. **Alt:** A sign reads “Maximum security” above a door tied shut with a shoelace.
- **Reference supported:** Two cyclists ride side by side. One twists around to stare at a passing rider; the other glares at him. The framing puts the passing rider in the foreground and the pair behind, with all three reactions visible. **Alt:** A cycling take on the Distracted Boyfriend meme: one rider twists to stare at a passing cyclist while his riding companion glares at him.
- **Reference not supported:** A cyclist glances back at a passing rider. No companion or reaction is visible. **Alt:** A cyclist glances back at a passing rider.
- **No supported reference:** A cat squints over the edge of a laptop under the words “Per my last email.” **Alt:** A cat squints over a laptop under the words “Per my last email.”

## Sources

- **Web accessibility guidance:** [W3C WAI alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) for context and function, and [W3C WAI guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/) for longer equivalents.
- **Worked examples:** [WebAIM's Alternative Text guide](https://webaim.org/techniques/alttext/) shows how context changes what an accurate, succinct description includes.
- **First-person practitioner guidance:** [Veronica Lewis on writing alt text for memes](https://veroniiiica.com/how-to-write-alt-text-for-memes/) shows why the specific words and visual cues that carry the punchline matter.
- **Supporting research:** [Gleason et al., *Making Memes Accessible* (ACM ASSETS, 2019)](https://doi.org/10.1145/3308561.3353792) reports that most of the 10 participants with vision impairments preferred the alt-text format because the visual description conveyed the character's emotional tone. The study did not test this skill's two-pass checklist.
