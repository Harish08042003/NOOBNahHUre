import Link from "next/link";
import { Shell } from "@/components/Shell";

export default function NotFound() {
  return <Shell><section className="hero"><div><h1>Page not found</h1><p>The requested route does not exist.</p><Link className="button" href="/">Return home</Link></div></section></Shell>;
}
