import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function CoachPage() {
  return <Shell><PageHeader eyebrow="AI Performance Coach" title="Evidence-based coaching" description="Recommendations are generated from observed events and clearly cited evidence." /><div className="empty">Analyze and verify gameplay before requesting coaching.</div></Shell>;
}
