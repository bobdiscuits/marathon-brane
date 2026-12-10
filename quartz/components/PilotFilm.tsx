import { QuartzComponent } from "./types"
import { pathToRoot } from "../util/path"

const PilotFilm: QuartzComponent = ({ fileData }) => {
  if (fileData.slug !== "Guides/Symbiosis-field-notes") return null
  const assets = pathToRoot(fileData.slug) + "/static/perimeter"
  return (
    <section class="field-film" aria-labelledby="watch">
      <h2 id="watch">Watch the field note</h2>
      <video controls playsInline preload="none" poster={assets + "/poster.png"}
        aria-label="Park the rigs inside. Silent illustrated film with open captions.">
        <source src={assets + "/pilot.mp4"} type="video/mp4" />
      </video>
      <p>62 seconds · Silent with captions · <a href={assets + "/transcript.txt"}>Read the transcript</a></p>
    </section>
  )
}

PilotFilm.css = ".field-film video { display: block; width: min(100%, 20rem); aspect-ratio: 9 / 16; background: #111; }"
export default PilotFilm
