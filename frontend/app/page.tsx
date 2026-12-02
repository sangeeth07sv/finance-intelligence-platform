"use client";
import { useState, type FormEvent } from "react";
export default function Home(){
 const [result,setResult]=useState<Record<string,number> | null>(null);
 const [status,setStatus]=useState("");
 const [busy,setBusy]=useState(false);
 async function run(e:FormEvent<HTMLFormElement>){
  e.preventDefault();setBusy(true);setStatus("");setResult(null);
  const form=new FormData(e.currentTarget);
  try {
   const response=await fetch((process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000")+"/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(Object.fromEntries([...form].map(([k,v])=>[k,Number(v)]))),signal:AbortSignal.timeout(90000)});
   if(!response.ok) throw Error("Request failed");
   setResult(await response.json());
  } catch {setStatus("Could not analyze the sample. Check the API connection and try again.");}
  finally {setBusy(false);}
 }
 return <main><header>AI ENGINEERING / 59</header><h1>Scenario Atlas</h1><p>Explore an illustrative cash-flow scenario and inspect assumptions.</p><div className="grid"><form onSubmit={run}><h2>Try a sample</h2><label>Baseline revenue<input name="revenue" type="number" min="0" max="1000000000" defaultValue="12000" required/></label><label>Fixed costs<input name="cost" type="number" min="0" max="1000000000" defaultValue="8000" required/></label><label>Revenue shock (%)<input name="shock" type="number" min="-100" max="100" defaultValue="-15" required/></label><button disabled={busy}>{busy?"Analyzing…":"Run analysis"}</button><p role="status">{status}</p></form><section><h2>Scenario comparison</h2>{result ? <><div className="metrics">{["baseline","scenario","revenue"].map(k=><div key={k}><small>{k}</small><strong>{new Intl.NumberFormat("en-US",{style:"currency",currency:"USD"}).format(result[k])}</strong></div>)}</div><p>Costs stay fixed. Shock applies once to baseline revenue. Sample data: synthetic, 2 Dec 2026.</p></> : <p>Run the sample to see results here.</p>}</section></div><footer>Educational simulation with hypothetical inputs.</footer></main>;
}
