import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function ChatPage() {
  return <Shell><PageHeader eyebrow="NOOBNahHUre AI" title="Ask verified questions" description="The conversational layer will answer only from stored, verified analysis data." /><section className="card"><div className="empty">Chat is unavailable until a verified analysis exists.</div><div className="field-row" style={{ marginTop: 16 }}><input placeholder="Ask about a player, team, or match" /><button className="button">Ask</button></div></section></Shell>;
}
