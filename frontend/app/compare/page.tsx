import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function ComparePage() {
  return <Shell><PageHeader eyebrow="Player Comparison" title="Compare evidence" description="Compare players only when their metrics use compatible match coverage." /><section className="card grid grid-2"><input placeholder="Player A" /><input placeholder="Player B" /><button className="button">Compare players</button></section></Shell>;
}
