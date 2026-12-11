import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function TeamsPage() {
  return <Shell><PageHeader eyebrow="Team Statistics" title="Team performance" description="Team metrics are generated from verified match events and configurable scoring rules." /><div className="empty">No verified team observations are available.</div></Shell>;
}
