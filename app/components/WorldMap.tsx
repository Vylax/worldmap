'use client'

import React, { useState, useEffect, useRef, useMemo } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { MapNode, TooltipState } from '@/types'
import nodesData from '@/data/nodes.json'

const WorldMap: React.FC = () => {
  const [tooltip, setTooltip] = useState<TooltipState>({
    visible: false,
    x: 0,
    y: 0,
    node: null
  })
  const [maxDistance, setMaxDistance] = useState(500) // Dynamic distance control
  const [maxConnectionsPerNode, setMaxConnectionsPerNode] = useState(4) // Dynamic connections control
  const [showControls, setShowControls] = useState(true) // Show/hide controls
  const svgRef = useRef<SVGSVGElement>(null)

  // Convert latitude/longitude to SVG coordinates
  const convertCoordinates = (lat: number, lng: number, width: number, height: number) => {
    // Convert to normalized coordinates (0-1)
    const x = (lng + 180) / 360
    const y = (90 - lat) / 180
    
    // Scale to SVG dimensions with padding
    const padding = 40
    return {
      x: padding + x * (width - padding * 2),
      y: padding + y * (height - padding * 2)
    }
  }

  // Calculate distance between two geographic points
  const calculateDistance = (lat1: number, lng1: number, lat2: number, lng2: number) => {
    const R = 6371 // Earth's radius in kilometers
    const dLat = (lat2 - lat1) * Math.PI / 180
    const dLng = (lng2 - lng1) * Math.PI / 180
    const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
              Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
              Math.sin(dLng/2) * Math.sin(dLng/2)
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a))
    return R * c
  }

  // Generate network connections based on proximity
  const generateConnections = () => {
    const connections: Array<{from: MapNode, to: MapNode, distance: number}> = []
    
    nodesData.forEach(node => {
      // Calculate distances to all other nodes
      const distances = nodesData
        .filter(otherNode => otherNode.id !== node.id)
        .map(otherNode => ({
          node: otherNode,
          distance: calculateDistance(
            node.latitude, node.longitude,
            otherNode.latitude, otherNode.longitude
          )
        }))
        .filter(item => item.distance <= maxDistance)
        .sort((a, b) => a.distance - b.distance)
        .slice(0, maxConnectionsPerNode)

      // Create connections to nearest neighbors
      distances.forEach(({ node: targetNode, distance }) => {
        // Avoid duplicate connections
        const exists = connections.some(conn => 
          (conn.from.id === node.id && conn.to.id === targetNode.id) ||
          (conn.from.id === targetNode.id && conn.to.id === node.id)
        )
        if (!exists) {
          connections.push({ from: node, to: targetNode, distance })
        }
      })
    })
    
    return connections
  }

  const handleNodeHover = (node: MapNode, event: React.MouseEvent) => {
    const rect = svgRef.current?.getBoundingClientRect()
    if (!rect) return

    setTooltip({
      visible: true,
      x: event.clientX - rect.left,
      y: event.clientY - rect.top,
      node
    })
  }

  const handleNodeLeave = () => {
    setTooltip({
      visible: false,
      x: 0,
      y: 0,
      node: null
    })
  }

  const mapWidth = 1000
  const mapHeight = 500
  
  // Generate network connections (memoized for performance)
  const connections = useMemo(() => generateConnections(), [maxDistance, maxConnectionsPerNode])

  return (
    <div className="relative w-full h-full min-h-[500px] bg-gradient-to-br from-slate-900 via-blue-900 to-indigo-900 rounded-lg overflow-hidden shadow-2xl">
      {/* Network Controls */}
      <div className="absolute top-4 left-4 z-40">
        {/* Toggle Button */}
        <button
          onClick={() => setShowControls(!showControls)}
          className="bg-gray-900/90 backdrop-blur-sm rounded-lg p-3 border border-gray-600 shadow-xl text-white hover:bg-gray-800/90 transition-colors duration-200 mb-2"
        >
          <span className="text-sm">⚙️ {showControls ? 'Hide' : 'Show'} Controls</span>
        </button>

        {/* Controls Panel */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: showControls ? 1 : 0, y: showControls ? 0 : -20 }}
          className={`bg-gray-900/90 backdrop-blur-sm rounded-lg p-4 border border-gray-600 shadow-xl ${showControls ? 'pointer-events-auto' : 'pointer-events-none'}`}
        >
          <h3 className="text-white text-sm font-semibold mb-3">Network Controls</h3>
          
          {/* Connection Stats */}
          <div className="mb-4 p-2 bg-gray-800/50 rounded text-center">
            <div className="text-xs text-gray-400">Active Connections</div>
            <div className="text-lg font-bold text-blue-400">{connections.length}</div>
          </div>
          
          {/* Max Distance Slider */}
          <div className="mb-4">
            <label className="block text-xs text-gray-300 mb-2">
              Max Distance: {maxDistance}km
            </label>
            <input
              type="range"
              min="200"
              max="15000"
              step="100"
              value={maxDistance}
              onChange={(e) => setMaxDistance(Number(e.target.value))}
              className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer slider"
            />
            <div className="flex justify-between text-xs text-gray-400 mt-1">
              <span>200km</span>
              <span>15000km</span>
            </div>
          </div>

          {/* Max Connections Slider */}
          <div className="mb-4">
            <label className="block text-xs text-gray-300 mb-2">
              Max Connections: {maxConnectionsPerNode}
            </label>
            <input
              type="range"
              min="1"
              max="8"
              step="1"
              value={maxConnectionsPerNode}
              onChange={(e) => setMaxConnectionsPerNode(Number(e.target.value))}
              className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer slider"
            />
            <div className="flex justify-between text-xs text-gray-400 mt-1">
              <span>1</span>
              <span>8</span>
            </div>
          </div>

          {/* Preset Buttons */}
          <div>
            <label className="block text-xs text-gray-300 mb-2">Quick Presets</label>
            <div className="grid grid-cols-2 gap-2">
              <button
                onClick={() => setMaxDistance(500)}
                className="px-2 py-1 text-xs bg-blue-600 text-white rounded hover:bg-blue-500 transition-colors"
              >
                Local (500km)
              </button>
              <button
                onClick={() => setMaxDistance(2000)}
                className="px-2 py-1 text-xs bg-green-600 text-white rounded hover:bg-green-500 transition-colors"
              >
                Regional (2000km)
              </button>
              <button
                onClick={() => setMaxDistance(8000)}
                className="px-2 py-1 text-xs bg-purple-600 text-white rounded hover:bg-purple-500 transition-colors"
              >
                Global (8000km)
              </button>
              <button
                onClick={() => setMaxDistance(15000)}
                className="px-2 py-1 text-xs bg-orange-600 text-white rounded hover:bg-orange-500 transition-colors"
              >
                Max (15000km)
              </button>
            </div>
          </div>
        </motion.div>
      </div>
      <svg
        ref={svgRef}
        width="100%"
        height="100%"
        viewBox={`0 0 ${mapWidth} ${mapHeight}`}
        className="absolute inset-0"
        style={{ background: 'linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #312e81 100%)' }}
      >
        {/* World map background pattern */}
        <defs>
          <pattern
            id="worldGrid"
            x="0"
            y="0"
            width="50"
            height="50"
            patternUnits="userSpaceOnUse"
          >
            <path
              d="M 50 0 L 0 0 0 50"
              fill="none"
              stroke="rgba(255,255,255,0.1)"
              strokeWidth="1"
            />
          </pattern>
          
          <radialGradient id="nodeGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="rgba(255,255,255,0.8)" />
            <stop offset="100%" stopColor="rgba(255,255,255,0.2)" />
          </radialGradient>
          
          <linearGradient id="connectionGradient" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="rgba(59, 130, 246, 0.6)" />
            <stop offset="50%" stopColor="rgba(255, 255, 255, 0.4)" />
            <stop offset="100%" stopColor="rgba(139, 92, 246, 0.6)" />
          </linearGradient>
          
          <filter id="connectionGlow">
            <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
            <feMerge> 
              <feMergeNode in="coloredBlur"/>
              <feMergeNode in="SourceGraphic"/>
            </feMerge>
          </filter>
        </defs>

        {/* Grid background */}
        <rect width="100%" height="100%" fill="url(#worldGrid)" />

        {/* Network connections based on node proximity */}
        <g className="network-connections" key={`network-${maxDistance}-${maxConnectionsPerNode}`}>
          {connections.map((connection, index) => {
            const fromCoords = convertCoordinates(
              connection.from.latitude, 
              connection.from.longitude, 
              mapWidth, 
              mapHeight
            )
            const toCoords = convertCoordinates(
              connection.to.latitude, 
              connection.to.longitude, 
              mapWidth, 
              mapHeight
            )
            
            // Calculate opacity based on distance (closer = more opaque)
            const opacity = Math.max(0.2, 1 - (connection.distance / 8000))
            
            return (
              <motion.line
                key={`connection-${connection.from.id}-${connection.to.id}-${index}`}
                x1={fromCoords.x}
                y1={fromCoords.y}
                x2={toCoords.x}
                y2={toCoords.y}
                stroke="url(#connectionGradient)"
                strokeWidth="1"
                opacity={opacity}
                filter="url(#connectionGlow)"
                initial={{ pathLength: 0, opacity: 0 }}
                animate={{ pathLength: 1, opacity: opacity }}
                transition={{ 
                  duration: 2, 
                  delay: index * 0.05,
                  ease: "easeInOut" 
                }}
                whileHover={{
                  strokeWidth: 2,
                  opacity: opacity * 1.5,
                  transition: { duration: 0.3 }
                }}
              />
            )
          })}
        </g>

        {/* Render nodes */}
        {nodesData.map((node: MapNode) => {
          const coords = convertCoordinates(node.latitude, node.longitude, mapWidth, mapHeight)
          
          return (
            <motion.g
              key={node.id}
              initial={{ opacity: 0, scale: 0 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: Math.random() * 2, duration: 0.5 }}
            >
              {/* Node glow effect */}
              <motion.circle
                cx={coords.x}
                cy={coords.y}
                r={node.size + 6}
                fill="url(#nodeGlow)"
                opacity={0.3}
                animate={{
                  scale: [1, 1.2, 1],
                  opacity: [0.3, 0.6, 0.3]
                }}
                transition={{
                  duration: 3,
                  repeat: Infinity,
                  ease: "easeInOut"
                }}
              />
              
              {/* Main node */}
              <motion.circle
                cx={coords.x}
                cy={coords.y}
                r={node.size}
                fill={node.color}
                stroke="rgba(255,255,255,0.8)"
                strokeWidth="2"
                className="cursor-pointer"
                onMouseEnter={(e) => handleNodeHover(node, e)}
                onMouseLeave={handleNodeLeave}
                whileHover={{ 
                  scale: 1.3,
                  stroke: "rgba(255,255,255,1)",
                  strokeWidth: 3
                }}
                transition={{ duration: 0.2 }}
              />
              
              {/* Node label for larger nodes */}
              {node.size > 8 && (
                <motion.text
                  x={coords.x}
                  y={coords.y + node.size + 16}
                  textAnchor="middle"
                  className="text-xs font-medium pointer-events-none select-none"
                  fill="rgba(255,255,255,0.9)"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  transition={{ delay: 1 }}
                >
                  {node.name}
                </motion.text>
              )}
            </motion.g>
          )
        })}
      </svg>

      {/* Tooltip */}
      <AnimatePresence>
        {tooltip.visible && tooltip.node && (
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.8 }}
            transition={{ duration: 0.15 }}
            className="absolute z-50 bg-gray-900/95 backdrop-blur-sm text-white px-4 py-3 rounded-lg shadow-xl border border-gray-600 pointer-events-none"
            style={{
              left: tooltip.x + 10,
              top: tooltip.y - 10,
              transform: 'translateY(-100%)'
            }}
          >
            <div className="text-sm font-bold text-blue-300 mb-1">
              {tooltip.node.name}
            </div>
            <div className="text-xs text-gray-300 mb-2">
              {tooltip.node.description}
            </div>
            <div className="text-xs text-gray-400">
              <div>Lat: {tooltip.node.latitude.toFixed(4)}°</div>
              <div>Lng: {tooltip.node.longitude.toFixed(4)}°</div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}

export default WorldMap 