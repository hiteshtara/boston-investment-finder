"use client";
import { useState } from "react";
import Link from "next/link";

export default function Home() {
  const [city, setCity] = useState("Boston");
  const [results, setResults] = useState([]);

  async function search() {
    const url = process.env.NEXT_PUBLIC_BACKEND_URL + "/listings?city=" + city;
    const resp = await fetch(url);
    const data = await resp.json();
    setResults(data.results);
  }

  return (
    <div style={{ padding: 40 }}>
      <h1>Boston Investment Finder</h1>
      <input
        placeholder="City"
        value={city}
        onChange={(e) => setCity(e.target.value)}
        style={{ padding: 10, marginRight: 10 }}
      />
      <button onClick={search} style={{ padding: 10 }}>
        Search
      </button>

      <div style={{ marginTop: 30 }}>
        {results.map((p, idx) => (
          <div key={idx} style={{ padding: 15, border: "1px solid #ccc", marginBottom: 10 }}>
            <strong>{p.address || "Unknown Address"}</strong><br/>
            Price: ${p.price?.toLocaleString() || "N/A"}<br/>
            Score: {p.score}
          </div>
        ))}
      </div>
    </div>
  );
}
