import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function PlayersPage() {
  return (
    <Shell>
      <PageHeader eyebrow="Player Statistics" title="Player intelligence" description="Real statistics appear only after verified events are attached to a player and match." />
      <section className="card">
        <div className="field-row"><input placeholder="Search player or alias" /><button className="button">Search</button></div>
        <div className="empty" style={{ marginTop: 18 }}>No player data yet. Add verified events to generate statistics.</div>
      </section>
    </Shell>
  );
}
