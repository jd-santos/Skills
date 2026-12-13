# Herdr App and Core

Use the `herdr` skill to confirm which Herdr generation is in use. Check the
installed `hc --skill` and `herdr-app --skill` before the first launch or layout
change; use `herdr-app commands` for exact arguments. Keep remote and legacy
controls out of this procedure.

## Verify the destination

1. Use `hc get "$HC_TERMINAL_ID"` and `herdr-app ls` to reconcile the caller's
   terminal with its space, tab, and pane. The visible layout and focus can
   change independently of the caller. If the intended target is ambiguous,
   stop and clarify it rather than attaching to whatever happens to be focused.
2. Confirm the project space and whether the request is for a new task tab or
   an existing split. Capture existing focus if a brief focus change will be
   needed, and don't overwrite a later user focus change.

## Launch and attach

1. Start interactive Pi with `hc run --bg --name <worker-name> --cwd <checkout> pi`.
   Capture the returned Core address. For a layout-only request, create and name
   shell terminals without Pi or task prompts. Use the exact checkout assigned
   to each worker. Do not use `--outlive-parent` without permission.
2. Attach the address with `herdr-app do terminal.keep --terminal <address>
   --place tab`. The installed `terminal.keep` targets the active App placement,
   not a caller-supplied space, tab or pane. Immediately before attaching, verify
   the App is showing the intended space. For a split, verify the intended tab
   and focused pane too, then substitute `right` or `down`. Use explicit IDs to
   select the approved destination only if necessary and within the user's
   scope. If correct placement cannot be verified, report the blocker instead
   of creating an invisible worker or attaching to an unrelated view.
3. Use `herdr-app ls` to verify the actual placement, including when the attach
   reports `pending`. Use the returned/discovered IDs with `tab.rename --id
   <tab-id> --name <task-title>` and `pane.rename --pane <pane-id> --name
   <worker-name>` under `herdr-app do`. Rename the new task tab and every new
   worker pane, including the first. Do not rename pre-existing user tabs or
   panes without being asked. For additional peers, repeat the launch and
   attach steps targeting the new task tab. Avoid a focus change where possible;
   if you had to change it, restore the original focus only if it is still
   appropriate and the user has not moved it since.
4. Wait for Pi readiness with the installed Core guidance before sending the
   task. Use `hc send <worker-name> "<bounded assignment>"`. Include the
   coordinator's verified Core address for a reply through `hc send` with the
   result or blocker. On a failed send or attach, check actual state before
   retrying; it might already have landed. Don't leave a failed launch running
   unnoticed: report its address and disposition. Never use a forced send to
   bypass a person's draft, approval, or block.

Report the verified tab title, pane names, and assignments. Where a launch is
only partly visible, say what is and is not attached. A running Core terminal
with no pane is not a visible peer.

## Close, don't just hide

Use the installed App's explicit `pane.close --pane <id>` or `tab.close --id
<id>` surface only for eligible panes or tabs under the skill's closeout rules.
These commands end the associated terminals; they are not just UI changes.
Do not pass a confirmation override. `terminal.park` hides a terminal but
leaves it running, so do not use it as cleanup. Verify the targeted pane or tab
actually closed. If you cannot verify that a finished helper is idle, has not
been adopted, and has no unsent input, leave it open and ask the user to check
before closing it.
