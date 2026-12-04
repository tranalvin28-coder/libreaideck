// The tool summaries were written as if we had run each tool ourselves ("Tested ...", "Ran ...").
// We have not benchmarked them in our own lab, so present them as the typical workflow instead.
const VERBS: Record<string, string> = {
  Ran: "running", Cloned: "cloning", Connected: "connecting", Deployed: "deploying", Generated: "generating",
  Indexed: "indexing", Rendered: "rendering", Upscaled: "upscaling", Automated: "automating",
};
export function typicalWorkflow(summary: string): string {
  let s = summary.trim();
  const m = s.match(/^(\w+)\s+(\S+)/);
  if (!m) return s;
  const [, first, second] = m;
  if (first === "Tested") {
    s = /ing$/i.test(second) ? s.replace(/^Tested\s+/, "") : s.replace(/^Tested\s+/, "running ");
  } else if (VERBS[first]) {
    s = s.replace(new RegExp("^" + first), VERBS[first]);
  } else {
    return s;
  }
  return s.charAt(0).toLowerCase() + s.slice(1);
}
