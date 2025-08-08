import WorldMap from './components/WorldMap'

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-900 flex items-center justify-center p-4">
      <div className="w-full max-w-7xl">
        <h1 className="text-4xl font-bold text-white text-center mb-8">
          Interactive World Map
        </h1>
        <WorldMap />
      </div>
    </main>
  )
} 