# Releasing the Brane

The source repository is bobdiscuits/marathon-brane. A push to main triggers the existing Deploy Quartz site to GitHub Pages workflow. Previewing and building locally do not trigger a deployment.

## Build and review locally

From a checkout of the candidate, use Node 22, then run the commands below. The build writes the site to public. The server prints its local URL.

    npm ci
    npx quartz build
    python3 scripts/check_reader_links.py public
    npx quartz build --serve

Open the homepage and follow the Perimeter field note. Open each of the three grievance records, the contribution guide and the offline console. Play the captioned film and open the transcript. The GitHub issue form lives on the remote default branch and becomes available there after release.

## Refresh from the author's Obsidian vault

For a new edition, copy the reader folders Brane, Guides, Leela and Mirror plus index.md and acknowledgments.md into content, preserving their names. Review any deletions in the destination against the source. The Mirror is a dated capture. Make any new evidence a separately attributed update.

Run the portable exporter in the source vault, from its root, with the output path pointing into this checkout.

    python3 _tools/export_console.py --portable --theme dark --output /path/to/marathon-brane-site/quartz/static/console.html

Build again after a refresh and inspect the Git diff before committing.

## Publish after approval

Use the exact reviewed commit. Fetch origin and confirm the current main tip is its ancestor. If main advanced since testing, integrate those changes and rebuild before publishing. Push the reviewed commit to main with an ordinary fast-forward push. In GitHub Actions, select the run for that commit and verify both the build and deploy jobs succeed.

On the public site, repeat the reader route in a private window. Check the three transcripts, video, poster, download, and social image at the Pages project path. Open the source-lead issue form while signed in and confirm the fields appear. Share the field note once those checks pass.

## Roll back a release

For a single release commit on main, create a revert commit with git revert on a checkout of current main, rebuild it, and push the revert through the same workflow. Verify the deployed homepage and one deep link. Record the release hash, revert hash and workflow run so later fixes start from the right version.

The pilot assets live in quartz/static/perimeter. A vault text refresh preserves this directory. When changing the cut, replace pilot.mp4, poster.png, field-note.png and transcript.txt together. Keep the duration and accessible name in quartz/components/PilotFilm.tsx in sync.

If the build fails, inspect the failed run before sharing any links. The deployment job depends on a successful build. Check the Pages deployment SHA to determine what readers actually see. If rollback removes the pilot, update any posts already shared with the working archive homepage while the repair is prepared.

Regenerate the Obsidian download after syncing the notes. From the vault root, set SITE to the absolute path of the Quartz checkout and run:

    python3 _tools/export_reader_vault.py --output "$SITE/quartz/static/marathon-brane-vault.zip" --site-content "$SITE/content"

Open the ZIP as an extracted folder in Obsidian. Check the homepage and the Perimeter view in Source records. The portable HTML reader and ZIP both ship from quartz/static.
