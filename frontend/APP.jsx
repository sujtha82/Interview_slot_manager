import { useState } from "react";

export default function App() {
  const [candidate, setCandidate] = useState("");
  const [slotTime, setSlotTime] = useState("");
  const [response, setResponse] = useState("");

  const handleSubmit = async () => {
    const res = await fetch("http://localhost:5000/interact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ candidate, slot_time: slotTime })
    });
    const data = await res.json();
    setResponse(data.response);
  };

  return (
    <div style={{ padding: 20, maxWidth: 500, margin: "0 auto" }}>
      <h2>Interview Slot Manager</h2>
      <input placeholder="Candidate Name" value={candidate} onChange={(e)=>setCandidate(e.target.value)} /><br/>
      <input placeholder="Slot Time (e.g., 10:00 AM)" value={slotTime} onChange={(e)=>setSlotTime(e.target.value)} /><br/>
      <button onClick={handleSubmit}>Submit</button>
      <p>{response}</p>
    </div>
  );
}
