# RailFreight AI - Smart Freight Monitoring System

A real-time freight monitoring system that combines Arduino sensors with a web dashboard to track train loading/unloading events and manage cargo requests efficiently.

## 🚂 Overview

RailFreight AI is an IoT-powered solution for railway freight management that:
- Monitors train loading/unloading events using Arduino IR sensors
- Provides real-time web dashboard with live tracking
- Manages cargo pickup requests through an intelligent interface
- Uses Supabase for backend data storage and real-time updates

## 📋 Features

### Hardware Components
- **Arduino UNO** with 2 IR sensors
- **IR Sensor 1**: Loading zone detection
- **IR Sensor 2**: Unloading zone detection
- **Serial communication** with Python bridge

### Software Components
- **Python Serial Bridge**: Reads Arduino data and posts to Supabase
- **Web Dashboard**: Real-time monitoring interface
- **Supabase Backend**: Database and real-time API
- **Smart Matching**: Automatic train-request matching within 10km radius

### Dashboard Features
- Live train status and location tracking
- Real-time event log with sensor data
- Interactive map with location pins
- Cargo request management system
- Statistics and efficiency metrics
- Responsive design with modern UI

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Arduino IDE
- Supabase account (free tier works)
- Hardware: Arduino UNO, 2x IR sensors, toy train setup

### 1. Clone/Download the Project
```bash
git clone <repository-url>
cd railfreight-ai
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Supabase Setup
1. Create a new project at [supabase.com](https://supabase.com)
2. Run the SQL setup script:
   - Go to Dashboard → SQL Editor → New Query
   - Copy and paste the contents of `supabase_setup.sql`
   - Execute the script
3. Enable Realtime:
   - Go to Database → Replication → supabase_realtime publication
   - Add both tables: `freight_events`, `loading_requests`
4. Get your API credentials:
   - Settings → API → Project URL & `anon` key
   - Update these in `serial_bridge.py` and `freight-dashboard.html`

### 4. Arduino Setup
1. Open `freight_arduino.ino` in Arduino IDE
2. Connect IR sensors:
   - IR1 (Loading) → Pin 2
   - IR2 (Unloading) → Pin 3
3. Upload the sketch to Arduino

### 5. Configure Serial Bridge
Edit `serial_bridge.py`:
```python
SUPABASE_URL = "your-supabase-url"
SUPABASE_KEY = "your-anon-key"
SERIAL_PORT = "COM5"  # Windows: COM3, COM4, etc. or /dev/ttyUSB0 for Linux
BAUD_RATE = 9600
```

### 6. Web Dashboard
Open `freight-dashboard.html` in a modern browser and update the Supabase credentials:
```javascript
const SUPABASE_URL = 'your-supabase-url';
const SUPABASE_KEY = 'your-anon-key';
```

## 🚀 Running the System

### 1. Start the Serial Bridge
```bash
python serial_bridge.py
```
This will:
- Connect to Arduino over serial
- Listen for JSON events
- Post data to Supabase in real-time

### 2. Open the Dashboard
Open `freight-dashboard.html` in your browser to view:
- Live train status
- Real-time events
- Request management
- Interactive map

## 📊 How It Works

### Event Flow
1. **Arduino Detection**: IR sensors detect train passing
2. **JSON Output**: Arduino sends JSON over Serial:
   ```json
   {"event_type":"loaded","location":"Chennai Port","cargo_type":"General"}
   ```
3. **Python Bridge**: Reads serial data and POSTs to Supabase
4. **Real-time Updates**: Dashboard receives live updates via Supabase Realtime
5. **Smart Matching**: System auto-matches nearby requests (within 10km)

### Request Management
- Users submit loading requests through the dashboard
- System automatically matches requests with available trains
- Status tracking: pending → matched → assigned → completed
- Efficiency metrics and analytics

## 🎛️ Configuration

### Arduino Settings
Edit `freight_arduino.ino`:
```cpp
const String LOAD_LOCATION = "Chennai Port";     // Loading zone name
const String UNLOAD_LOCATION = "Perambur Yard";  // Unloading zone name
const String CARGO_TYPE = "General";            // Default cargo type
const unsigned long DEBOUNCE_MS = 3000;          // Sensor debounce time
```

### Matching Radius
Edit the dashboard to change auto-matching distance:
```javascript
const MATCH_RADIUS_KM = 10; // Distance in km for auto-matching
```

## 📁 Project Structure

```
railfreight-ai/
├── freight_arduino.ino      # Arduino sketch
├── serial_bridge.py         # Python serial-to-Supabase bridge
├── freight-dashboard.html   # Web dashboard (single file)
├── supabase_setup.sql       # Database setup script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Troubleshooting

### Common Issues

**Arduino not connecting:**
- Check COM port (Windows) or `/dev/ttyUSB0` (Linux)
- Ensure Arduino is powered and USB cable is secure
- Verify baud rate matches (9600)

**Supabase connection errors:**
- Verify URL and API keys are correct
- Check that tables were created successfully
- Ensure Realtime is enabled for both tables

**Dashboard not updating:**
- Check browser console for errors
- Verify Supabase credentials in HTML file
- Ensure serial bridge is running and receiving data

**Sensor not triggering:**
- Check IR sensor wiring and power
- Verify sensors are positioned correctly
- Adjust debounce timing if needed

## 🎯 Use Cases

- **Railway yards**: Monitor loading/unloading operations
- **Port logistics**: Track cargo movements
- **Industrial sites**: Monitor material transport
- **Smart cities**: IoT-based freight tracking
- **Educational**: Learn IoT, web development, and database integration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
- Check the troubleshooting section above
- Review the code comments for detailed explanations
- Test with the sample data provided in the SQL setup

---

**Built with ❤️ using Arduino, Python, Supabase, and modern web technologies**

 how to run 
1. Install dependencies: `pip install -r requirements.txt`
2. Run the serial bridge: `python serial_bridge.py`
3. Open the dashboard: `freight-dashboard.html`
4. Configure your Supabase credentials in the HTML file
5. Test with sample data from the SQL setup.
