# ⚽ FIFA Player Analytics Dashboard

An interactive analytics dashboard for FIFA 18 player data built with Streamlit and Plotly.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.29+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎯 Features

### 🏠 Home Dashboard
- Overview statistics (17,000+ players, 650+ clubs, 160+ nations)
- Top 10 players by rating and market value
- Interactive charts showing player distribution by position and nationality
- Age distribution analysis

### 🧍 Player Analysis
- FIFA-style player cards with photos
- Radar charts for key attributes
- Detailed statistics with progress bars
- Position ratings across all positions
- Direct image loading from URLs (player photos, flags, club logos)

### 🏟️ Club Analysis
- Comprehensive club statistics
- Player distribution by position and nationality
- Top 3 players by rating and value
- Full squad roster with sortable tables

### 🌍 National Team Analysis
- National team statistics and insights
- Player distribution by position and clubs
- Top 3 players by rating and value
- Rating distribution histograms
- Complete player roster

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd FIFI18-Analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser at:
```
http://localhost:8501
```

## 📁 Project Structure

```
FIFI18-Analysis/
├── app.py                      # Main application entry point
├── data                        # FIFA 18 dataset (CSV format)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── src/
    ├── config.py              # Application configuration
    ├── data_loader.py         # Data loading and preprocessing
    ├── charts.py              # Chart creation functions
    ├── styles.py              # CSS and HTML styling
    ├── utils.py               # Utility functions
    ├── components/
    │   ├── sidebar.py         # Sidebar navigation
    │   └── metrics.py         # Metrics display components
    └── pages/
        ├── home.py            # Home dashboard
        ├── player_analysis.py # Player analysis page
        ├── club_analysis.py   # Club analysis page
        └── nation_analysis.py # National team analysis page
```

## 🛠️ Technologies

- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive visualizations

## 📊 Dataset

The dataset contains FIFA 18 player data including:
- 17,000+ professional football players
- 650+ clubs from top leagues worldwide
- 160+ national teams
- Detailed player attributes (pace, shooting, passing, dribbling, defending, physical)
- Position ratings for all positions
- Market values and wages
- Player photos, national flags, and club logos

## ✨ Key Features

### Performance
- Efficient data caching with `@st.cache_data`
- Fast loading times after initial data load
- Optimized chart rendering

### User Interface
- Responsive design for all screen sizes
- FIFA-inspired player cards
- Fixed charts (no accidental resizing)
- Hover tooltips for detailed information
- Intuitive navigation

### Data Visualization
- Radar charts for player attributes
- Bar charts for statistics comparison
- Pie charts for distribution analysis
- Histograms for rating distributions
- Interactive tables with sorting

## 🎮 Usage

1. **Home Page**: Start here to see overall statistics and top players
2. **Player Analysis**: Search for any player to see their detailed stats and FIFA card
3. **Club Analysis**: Select a club to analyze their squad composition and top players
4. **National Team Analysis**: Explore national teams and their player pools

## 📝 Notes

- Charts are fixed to prevent accidental resizing
- Images load directly from external URLs (requires internet connection)
- Some image URLs may be broken due to external source changes
- Data is cached for optimal performance

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available for personal and educational use.

## 🙏 Acknowledgments

- FIFA 18 data from SoFIFA
- Built with Streamlit, Plotly, and Pandas
- Player images and logos from external sources

---

**Built with ❤️ using Python, Streamlit, and Plotly**
