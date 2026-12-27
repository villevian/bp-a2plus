// Run this in the Google AI Studio tab (javascript_tool) right after the page loads, BEFORE pressing Run.
// AI Studio plays the track aloud while it is generated, through AudioContext. This sends that sound to a silent gain node.
// The Play button and Download still work normally. Repeat after every page reload. Checked 27.12.2026.
if (!window.__quiet) {
  window.__quiet = true;
  const oc = AudioNode.prototype.connect;
  AudioNode.prototype.connect = function (d, ...r) {
    if (d instanceof AudioDestinationNode) {
      const g = this.context.createGain(); g.gain.value = 0;
      oc.call(g, d); oc.call(this, g); return d;
    }
    return oc.call(this, d, ...r);
  };
}
