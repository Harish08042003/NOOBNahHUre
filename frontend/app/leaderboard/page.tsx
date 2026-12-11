import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function LeaderboardPage() {
  return <Shell><PageHeader eyebrow="Tournament" title="Leaderboard" description="Tournament rankings require a tournament scoring configuration and verified events." /><div className="empty">No tournament data has been verified.</div></Shell>;
}
