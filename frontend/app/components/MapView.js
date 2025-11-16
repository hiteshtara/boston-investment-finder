"use client";

import dynamic from "next/dynamic";
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

export default function MapView({ lat = 42.361, lng = -71.057 }) {
  return (
    <div style={{ height: "400px", width: "100%", marginTop: 20 }}>
      <MapContainer center={[lat, lng]} zoom={12} style={{ height: "100%", width: "100%" }}>
        <TileLayer url="https://tile.openstreetmap.org/{z}/{x}/{y}.png" />
        <Marker position={[lat, lng]}>
          <Popup>Boston</Popup>
        </Marker>
      </MapContainer>
    </div>
  );
}
