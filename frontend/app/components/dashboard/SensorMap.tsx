"use client"

import { useEffect } from "react"
import { MapContainer, TileLayer, Marker, Popup, useMap } from "react-leaflet"
import L from "leaflet"
import "leaflet/dist/leaflet.css"

export interface MapSensor {
  id: number
  name: string
  sensor_type: string
  location_name?: string | null
  latitude?: number | null
  longitude?: number | null
  is_active: boolean
  battery_level: number
  last_seen?: string | null
}

const TYPE_COLORS: Record<string, string> = {
  temperature: "#ef4444",
  humidity: "#3b82f6",
  smoke: "#f97316",
  gas: "#a855f7",
  motion: "#eab308",
  soil_moisture: "#16a34a",
  wind_speed: "#06b6d4",
  rainfall: "#2563eb",
}

function FitBounds({ points }: { points: [number, number][] }) {
  const map = useMap()
  useEffect(() => {
    if (points.length > 0) {
      map.fitBounds(L.latLngBounds(points).pad(0.3))
    }
  }, [map, points])
  return null
}

export default function SensorMap({ sensors }: { sensors: MapSensor[] }) {
  const located = sensors.filter(
    (s): s is MapSensor & { latitude: number; longitude: number } =>
      s.latitude != null && s.longitude != null
  )

  if (located.length === 0) {
    return (
      <div className="h-[500px] flex items-center justify-center bg-gray-100 rounded-lg text-muted-foreground">
        Aucun capteur géolocalisé
      </div>
    )
  }

  return (
    <MapContainer
      center={[located[0].latitude, located[0].longitude]}
      zoom={12}
      className="h-[500px] w-full rounded-lg z-0"
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      <FitBounds points={located.map((s) => [s.latitude, s.longitude])} />
      {located.map((s) => (
        <Marker
          key={s.id}
          position={[s.latitude, s.longitude]}
          icon={L.divIcon({
            className: "",
            html: `<div style="width:16px;height:16px;border-radius:50%;background:${TYPE_COLORS[s.sensor_type] || "#6b7280"};border:2px solid white;box-shadow:0 1px 4px rgba(0,0,0,.4)"></div>`,
            iconSize: [16, 16],
            iconAnchor: [8, 8],
          })}
        >
          <Popup>
            <div className="text-sm">
              <p className="font-bold">{s.name}</p>
              <p>Type: {s.sensor_type}</p>
              <p>Lieu: {s.location_name || "—"}</p>
              <p>Batterie: {Math.round(s.battery_level)}%</p>
              <p>Statut: {s.is_active ? "actif" : "inactif"}</p>
              {s.last_seen && <p>Dernière donnée: {new Date(s.last_seen).toLocaleString("fr-FR")}</p>}
            </div>
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  )
}
