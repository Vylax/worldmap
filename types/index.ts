export interface MapNode {
  id: string
  name: string
  latitude: number
  longitude: number
  size: number
  color: string
  category: string
  description: string
}

export interface Coordinates {
  x: number
  y: number
}

export interface ViewBox {
  minX: number
  minY: number
  width: number
  height: number
}

export interface TooltipState {
  visible: boolean
  x: number
  y: number
  node: MapNode | null
} 