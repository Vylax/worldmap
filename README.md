# Interactive World Map

A dynamic world map built with Next.js, React, and Framer Motion that displays interactive nodes representing cities and locations around the world.

## Features

- **Interactive Nodes**: Hover over nodes to see detailed information
- **Smooth Animations**: Framer Motion animations for node interactions
- **Real World Coordinates**: Uses actual latitude/longitude coordinates
- **Responsive Design**: Works on different screen sizes
- **Modern UI**: Beautiful gradient backgrounds and smooth transitions
- **Customizable**: Easy to modify node data and styling

## Getting Started

### Prerequisites

- Node.js (version 18 or higher)
- npm or yarn

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

## Customization

### Adding New Nodes

Edit the `data/nodes.json` file to add new locations:

```json
{
  "id": "unique-id",
  "name": "City Name",
  "latitude": 40.7128,
  "longitude": -74.0060,
  "size": 10,
  "color": "#3b82f6",
  "category": "major-city",
  "description": "Description of the location"
}
```

### Styling

- Modify `app/globals.css` for global styles
- Update `tailwind.config.js` for custom Tailwind configurations
- Edit the WorldMap component for map-specific styling

## Technologies Used

- **Next.js 14**: React framework
- **TypeScript**: Type safety
- **Framer Motion**: Animations
- **Tailwind CSS**: Styling
- **SVG**: Map graphics

## Project Structure

```
├── app/
│   ├── components/
│   │   └── WorldMap.tsx
│   ├── globals.css
│   ├── layout.tsx
│   └── page.tsx
├── data/
│   └── nodes.json
├── types/
│   └── index.ts
└── README.md
```

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the [MIT License](LICENSE). 