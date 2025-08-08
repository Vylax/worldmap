#!/usr/bin/env python3
import json
import random

# Enhanced nodes for better continent representation
additional_nodes = [
    # Europe - more coastal and inland cities
    {"id": "berlin", "name": "Berlin", "latitude": 52.5200, "longitude": 13.4050, "size": 8, "color": "#ef4444", "category": "major-city", "description": "Capital of Germany"},
    {"id": "madrid", "name": "Madrid", "latitude": 40.4168, "longitude": -3.7038, "size": 7, "color": "#f59e0b", "category": "major-city", "description": "Capital of Spain"},
    {"id": "rome", "name": "Rome", "latitude": 41.9028, "longitude": 12.4964, "size": 7, "color": "#8b5cf6", "category": "major-city", "description": "Capital of Italy"},
    {"id": "stockholm", "name": "Stockholm", "latitude": 59.3293, "longitude": 18.0686, "size": 6, "color": "#06b6d4", "category": "major-city", "description": "Capital of Sweden"},
    {"id": "oslo", "name": "Oslo", "latitude": 59.9139, "longitude": 10.7522, "size": 5, "color": "#10b981", "category": "major-city", "description": "Capital of Norway"},
    {"id": "helsinki", "name": "Helsinki", "latitude": 60.1699, "longitude": 24.9384, "size": 5, "color": "#84cc16", "category": "major-city", "description": "Capital of Finland"},
    {"id": "lisbon", "name": "Lisbon", "latitude": 38.7223, "longitude": -9.1393, "size": 6, "color": "#f97316", "category": "major-city", "description": "Capital of Portugal"},
    {"id": "dublin", "name": "Dublin", "latitude": 53.3498, "longitude": -6.2603, "size": 5, "color": "#059669", "category": "major-city", "description": "Capital of Ireland"},
    {"id": "vienna", "name": "Vienna", "latitude": 48.2082, "longitude": 16.3738, "size": 6, "color": "#dc2626", "category": "major-city", "description": "Capital of Austria"},
    {"id": "warsaw", "name": "Warsaw", "latitude": 52.2297, "longitude": 21.0122, "size": 6, "color": "#991b1b", "category": "major-city", "description": "Capital of Poland"},
    
    # Asia - more coverage across the continent
    {"id": "shanghai", "name": "Shanghai", "latitude": 31.2304, "longitude": 121.4737, "size": 12, "color": "#dc2626", "category": "major-city", "description": "Financial hub of China"},
    {"id": "hong-kong", "name": "Hong Kong", "latitude": 22.3193, "longitude": 114.1694, "size": 10, "color": "#f59e0b", "category": "major-city", "description": "Special Administrative Region"},
    {"id": "seoul", "name": "Seoul", "latitude": 37.5665, "longitude": 126.9780, "size": 11, "color": "#8b5cf6", "category": "major-city", "description": "Capital of South Korea"},
    {"id": "bangkok", "name": "Bangkok", "latitude": 13.7563, "longitude": 100.5018, "size": 9, "color": "#06b6d4", "category": "major-city", "description": "Capital of Thailand"},
    {"id": "jakarta", "name": "Jakarta", "latitude": -6.2088, "longitude": 106.8456, "size": 10, "color": "#10b981", "category": "major-city", "description": "Capital of Indonesia"},
    {"id": "manila", "name": "Manila", "latitude": 14.5995, "longitude": 120.9842, "size": 9, "color": "#84cc16", "category": "major-city", "description": "Capital of Philippines"},
    {"id": "kuala-lumpur", "name": "Kuala Lumpur", "latitude": 3.1390, "longitude": 101.6869, "size": 8, "color": "#f97316", "category": "major-city", "description": "Capital of Malaysia"},
    {"id": "delhi", "name": "Delhi", "latitude": 28.7041, "longitude": 77.1025, "size": 13, "color": "#059669", "category": "major-city", "description": "Capital region of India"},
    {"id": "karachi", "name": "Karachi", "latitude": 24.8607, "longitude": 67.0011, "size": 11, "color": "#991b1b", "category": "major-city", "description": "Largest city in Pakistan"},
    {"id": "tehran", "name": "Tehran", "latitude": 35.6892, "longitude": 51.3890, "size": 9, "color": "#7c3aed", "category": "major-city", "description": "Capital of Iran"},
    {"id": "istanbul", "name": "Istanbul", "latitude": 41.0082, "longitude": 28.9784, "size": 10, "color": "#ec4899", "category": "major-city", "description": "Largest city in Turkey"},
    {"id": "baghdad", "name": "Baghdad", "latitude": 33.3152, "longitude": 44.3661, "size": 8, "color": "#a855f7", "category": "major-city", "description": "Capital of Iraq"},
    {"id": "kabul", "name": "Kabul", "latitude": 34.5553, "longitude": 69.2075, "size": 7, "color": "#6366f1", "category": "major-city", "description": "Capital of Afghanistan"},
    {"id": "tashkent", "name": "Tashkent", "latitude": 41.2995, "longitude": 69.2401, "size": 6, "color": "#14b8a6", "category": "major-city", "description": "Capital of Uzbekistan"},
    {"id": "almaty", "name": "Almaty", "latitude": 43.2220, "longitude": 76.8512, "size": 6, "color": "#0ea5e9", "category": "major-city", "description": "Largest city in Kazakhstan"},
    {"id": "novosibirsk", "name": "Novosibirsk", "latitude": 55.0084, "longitude": 82.9357, "size": 7, "color": "#6366f1", "category": "regional-hub", "description": "Largest city in Siberia"},
    {"id": "yekaterinburg", "name": "Yekaterinburg", "latitude": 56.8431, "longitude": 60.6454, "size": 6, "color": "#7c3aed", "category": "regional-hub", "description": "Major city in Russia"},
    
    # Africa - better coverage
    {"id": "lagos", "name": "Lagos", "latitude": 6.5244, "longitude": 3.3792, "size": 12, "color": "#f97316", "category": "major-city", "description": "Largest city in Nigeria"},
    {"id": "kinshasa", "name": "Kinshasa", "latitude": -4.4419, "longitude": 15.2663, "size": 10, "color": "#84cc16", "category": "major-city", "description": "Capital of Democratic Republic of Congo"},
    {"id": "nairobi", "name": "Nairobi", "latitude": -1.2921, "longitude": 36.8219, "size": 8, "color": "#10b981", "category": "major-city", "description": "Capital of Kenya"},
    {"id": "addis-ababa", "name": "Addis Ababa", "latitude": 9.1450, "longitude": 40.4897, "size": 7, "color": "#059669", "category": "major-city", "description": "Capital of Ethiopia"},
    {"id": "dakar", "name": "Dakar", "latitude": 14.7167, "longitude": -17.4677, "size": 6, "color": "#dc2626", "category": "major-city", "description": "Capital of Senegal"},
    {"id": "casablanca", "name": "Casablanca", "latitude": 33.5731, "longitude": -7.5898, "size": 8, "color": "#991b1b", "category": "major-city", "description": "Largest city in Morocco"},
    {"id": "tunis", "name": "Tunis", "latitude": 36.8065, "longitude": 10.1815, "size": 6, "color": "#f59e0b", "category": "major-city", "description": "Capital of Tunisia"},
    {"id": "algiers", "name": "Algiers", "latitude": 36.7538, "longitude": 3.0588, "size": 7, "color": "#8b5cf6", "category": "major-city", "description": "Capital of Algeria"},
    {"id": "dar-es-salaam", "name": "Dar es Salaam", "latitude": -6.7924, "longitude": 39.2083, "size": 7, "color": "#06b6d4", "category": "major-city", "description": "Largest city in Tanzania"},
    {"id": "johannesburg", "name": "Johannesburg", "latitude": -26.2041, "longitude": 28.0473, "size": 9, "color": "#a855f7", "category": "major-city", "description": "Largest city in South Africa"},
    {"id": "luanda", "name": "Luanda", "latitude": -8.8390, "longitude": 13.2894, "size": 7, "color": "#ec4899", "category": "major-city", "description": "Capital of Angola"},
    {"id": "maputo", "name": "Maputo", "latitude": -25.9692, "longitude": 32.5732, "size": 6, "color": "#7c3aed", "category": "major-city", "description": "Capital of Mozambique"},
    
    # North America - more coverage
    {"id": "los-angeles", "name": "Los Angeles", "latitude": 34.0522, "longitude": -118.2437, "size": 11, "color": "#3b82f6", "category": "major-city", "description": "Entertainment capital of the world"},
    {"id": "chicago", "name": "Chicago", "latitude": 41.8781, "longitude": -87.6298, "size": 10, "color": "#ef4444", "category": "major-city", "description": "Third largest city in the US"},
    {"id": "miami", "name": "Miami", "latitude": 25.7617, "longitude": -80.1918, "size": 8, "color": "#f59e0b", "category": "major-city", "description": "Gateway to Latin America"},
    {"id": "vancouver", "name": "Vancouver", "latitude": 49.2827, "longitude": -123.1207, "size": 7, "color": "#10b981", "category": "major-city", "description": "Major city in Canada"},
    {"id": "montreal", "name": "Montreal", "latitude": 45.5017, "longitude": -73.5673, "size": 8, "color": "#059669", "category": "major-city", "description": "Largest city in Quebec"},
    {"id": "mexico-city", "name": "Mexico City", "latitude": 19.4326, "longitude": -99.1332, "size": 13, "color": "#dc2626", "category": "major-city", "description": "Capital of Mexico"},
    {"id": "guatemala-city", "name": "Guatemala City", "latitude": 14.6349, "longitude": -90.5069, "size": 7, "color": "#991b1b", "category": "major-city", "description": "Capital of Guatemala"},
    {"id": "san-jose", "name": "San José", "latitude": 9.9281, "longitude": -84.0907, "size": 6, "color": "#8b5cf6", "category": "major-city", "description": "Capital of Costa Rica"},
    {"id": "panama-city", "name": "Panama City", "latitude": 8.5380, "longitude": -79.3762, "size": 7, "color": "#06b6d4", "category": "major-city", "description": "Capital of Panama"},
    {"id": "havana", "name": "Havana", "latitude": 23.1136, "longitude": -82.3666, "size": 7, "color": "#84cc16", "category": "major-city", "description": "Capital of Cuba"},
    
    # South America - more coverage
    {"id": "rio-de-janeiro", "name": "Rio de Janeiro", "latitude": -22.9068, "longitude": -43.1729, "size": 10, "color": "#84cc16", "category": "major-city", "description": "Former capital of Brazil"},
    {"id": "buenos-aires", "name": "Buenos Aires", "latitude": -34.6118, "longitude": -58.3960, "size": 11, "color": "#f97316", "category": "major-city", "description": "Capital of Argentina"},
    {"id": "santiago", "name": "Santiago", "latitude": -33.4489, "longitude": -70.6693, "size": 8, "color": "#059669", "category": "major-city", "description": "Capital of Chile"},
    {"id": "bogota", "name": "Bogotá", "latitude": 4.7110, "longitude": -74.0721, "size": 9, "color": "#dc2626", "category": "major-city", "description": "Capital of Colombia"},
    {"id": "caracas", "name": "Caracas", "latitude": 10.4806, "longitude": -66.9036, "size": 8, "color": "#991b1b", "category": "major-city", "description": "Capital of Venezuela"},
    {"id": "quito", "name": "Quito", "latitude": -0.1807, "longitude": -78.4678, "size": 7, "color": "#f59e0b", "category": "major-city", "description": "Capital of Ecuador"},
    {"id": "la-paz", "name": "La Paz", "latitude": -16.4897, "longitude": -68.1193, "size": 7, "color": "#8b5cf6", "category": "major-city", "description": "Capital of Bolivia"},
    {"id": "montevideo", "name": "Montevideo", "latitude": -34.9011, "longitude": -56.1645, "size": 6, "color": "#06b6d4", "category": "major-city", "description": "Capital of Uruguay"},
    {"id": "asuncion", "name": "Asunción", "latitude": -25.2637, "longitude": -57.5759, "size": 6, "color": "#10b981", "category": "major-city", "description": "Capital of Paraguay"},
    {"id": "georgetown", "name": "Georgetown", "latitude": 6.8013, "longitude": -58.1551, "size": 5, "color": "#a855f7", "category": "major-city", "description": "Capital of Guyana"},
    
    # Oceania - more coverage
    {"id": "melbourne", "name": "Melbourne", "latitude": -37.8136, "longitude": 144.9631, "size": 9, "color": "#10b981", "category": "major-city", "description": "Cultural capital of Australia"},
    {"id": "brisbane", "name": "Brisbane", "latitude": -27.4698, "longitude": 153.0251, "size": 7, "color": "#84cc16", "category": "major-city", "description": "Capital of Queensland"},
    {"id": "perth", "name": "Perth", "latitude": -31.9505, "longitude": 115.8605, "size": 7, "color": "#f97316", "category": "major-city", "description": "Capital of Western Australia"},
    {"id": "adelaide", "name": "Adelaide", "latitude": -34.9285, "longitude": 138.6007, "size": 6, "color": "#059669", "category": "major-city", "description": "Capital of South Australia"},
    {"id": "auckland", "name": "Auckland", "latitude": -36.8485, "longitude": 174.7633, "size": 7, "color": "#dc2626", "category": "major-city", "description": "Largest city in New Zealand"},
    {"id": "wellington", "name": "Wellington", "latitude": -41.2865, "longitude": 174.7762, "size": 6, "color": "#991b1b", "category": "major-city", "description": "Capital of New Zealand"},
    {"id": "suva", "name": "Suva", "latitude": -18.1248, "longitude": 178.4501, "size": 4, "color": "#8b5cf6", "category": "major-city", "description": "Capital of Fiji"},
    {"id": "port-moresby", "name": "Port Moresby", "latitude": -9.4438, "longitude": 147.1803, "size": 5, "color": "#06b6d4", "category": "major-city", "description": "Capital of Papua New Guinea"},
    
    # Island nations and strategic points
    {"id": "reykjavik", "name": "Reykjavik", "latitude": 64.1466, "longitude": -21.9426, "size": 4, "color": "#0ea5e9", "category": "capital", "description": "Capital of Iceland"},
    {"id": "gibraltar", "name": "Gibraltar", "latitude": 36.1408, "longitude": -5.3536, "size": 3, "color": "#a855f7", "category": "strategic", "description": "Strategic Mediterranean point"},
    {"id": "malta", "name": "Malta", "latitude": 35.8997, "longitude": 14.5147, "size": 3, "color": "#ec4899", "category": "strategic", "description": "Mediterranean island nation"},
    {"id": "cyprus", "name": "Cyprus", "latitude": 35.1264, "longitude": 33.4299, "size": 4, "color": "#7c3aed", "category": "strategic", "description": "Mediterranean island"},
    {"id": "tahiti", "name": "Tahiti", "latitude": -17.6797, "longitude": -149.4068, "size": 4, "color": "#14b8a6", "category": "island", "description": "Largest island in French Polynesia"},
    {"id": "mauritius", "name": "Mauritius", "latitude": -20.3484, "longitude": 57.5522, "size": 4, "color": "#0ea5e9", "category": "island", "description": "Island nation in Indian Ocean"},
    {"id": "maldives", "name": "Maldives", "latitude": 3.2028, "longitude": 73.2207, "size": 3, "color": "#6366f1", "category": "island", "description": "Island nation in Indian Ocean"},
    {"id": "seychelles", "name": "Seychelles", "latitude": -4.6796, "longitude": 55.4920, "size": 3, "color": "#14b8a6", "category": "island", "description": "Island nation in Indian Ocean"},
    {"id": "madagascar", "name": "Madagascar", "latitude": -18.7669, "longitude": 46.8691, "size": 6, "color": "#0ea5e9", "category": "island", "description": "Large island nation off East Africa"},
    {"id": "sri-lanka", "name": "Sri Lanka", "latitude": 7.8731, "longitude": 80.7718, "size": 6, "color": "#6366f1", "category": "island", "description": "Island nation south of India"},
    {"id": "taiwan", "name": "Taiwan", "latitude": 25.0330, "longitude": 121.5654, "size": 8, "color": "#14b8a6", "category": "island", "description": "Island in East Asia"},
    {"id": "corsica", "name": "Corsica", "latitude": 42.0396, "longitude": 9.0129, "size": 3, "color": "#0ea5e9", "category": "island", "description": "French island in Mediterranean"},
    {"id": "sardinia", "name": "Sardinia", "latitude": 40.1209, "longitude": 9.0129, "size": 4, "color": "#6366f1", "category": "island", "description": "Italian island in Mediterranean"},
    {"id": "sicily", "name": "Sicily", "latitude": 37.5999, "longitude": 14.0153, "size": 4, "color": "#14b8a6", "category": "island", "description": "Italian island in Mediterranean"},
    {"id": "crete", "name": "Crete", "latitude": 35.2401, "longitude": 24.8093, "size": 4, "color": "#0ea5e9", "category": "island", "description": "Greek island in Mediterranean"}
]

# Load existing nodes
with open('../data/nodes.json', 'r') as f:
    data = json.load(f)

# Add new nodes
data['nodes'].extend(additional_nodes)

# Save updated file
with open('../data/nodes_extended.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"Added {len(additional_nodes)} new nodes. Total: {len(data['nodes'])} nodes")
print("Generated nodes_extended.json with enhanced coverage for low-poly continent representation") 