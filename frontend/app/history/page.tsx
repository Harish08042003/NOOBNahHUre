import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function HistoryPage() {
  return <Shell><PageHeader eyebrow="Analysis History" title="Previous analyses" description="Review jobs, evidence coverage, and corrections from earlier work." /><div className="empty">No analyses have been created in this environment.</div></Shell>;
}
