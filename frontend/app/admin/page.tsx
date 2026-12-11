import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function AdminPage() {
  return <Shell><PageHeader eyebrow="Admin Dashboard" title="Operations" description="Monitor processing, API usage, and validation quality." /><section className="grid grid-3"><div className="card"><div className="stat">0</div><div className="stat-label">Jobs today</div></div><div className="card"><div className="stat">0</div><div className="stat-label">Verified events</div></div><div className="card"><div className="stat">N/A</div><div className="stat-label">Validated accuracy</div></div></section></Shell>;
}
