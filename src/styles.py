"""CSS styles for the application"""

CUSTOM_CSS = """
<style>
    .fifa-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 15px;
        padding: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    
    .rating-big {
        font-size: 72px;
        font-weight: bold;
        color: #ffd700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    
    .player-name {
        font-size: 28px;
        font-weight: bold;
        margin: 10px 0;
    }
    
    .stat-box {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        padding: 10px;
        margin: 5px;
        display: inline-block;
        min-width: 60px;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 20px;
        color: white;
        text-align: center;
    }
    
    .top-player-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        border-radius: 10px;
        padding: 15px;
        color: white;
        margin: 5px 0;
    }
    
    .info-card {
        background: #1e1e2e;
        padding: 15px;
        border-radius: 10px;
        color: white;
    }
    
    .info-card p {
        margin: 8px 0;
    }
    
    .footer {
        text-align: center;
        color: #666;
        padding: 20px;
    }
</style>
"""


def get_fifa_card_html(name, overall, potential, age, positions, photo_url=None):
    """Generate FIFA-style card HTML with player photo"""
    photo_html = ""
    if photo_url:
        photo_html = f'<img src="{photo_url}" style="width: 96px; height: 96px; margin-bottom: 10px;" onerror="this.style.display=\'none\'">'
    
    return f"""
    <div class="fifa-card">
        {photo_html}
        <div class="rating-big">{overall}</div>
        <div class="player-name">{name}</div>
        <div style="font-size: 16px; color: #aaa;">{positions}</div>
        <hr style="border-color: rgba(255,255,255,0.2);">
        <div style="display: flex; justify-content: space-around; margin-top: 15px;">
            <div class="stat-box">
                <div style="font-size: 12px; color: #aaa;">AGE</div>
                <div style="font-size: 20px; font-weight: bold;">{age}</div>
            </div>
            <div class="stat-box">
                <div style="font-size: 12px; color: #aaa;">POT</div>
                <div style="font-size: 20px; font-weight: bold;">{potential}</div>
            </div>
        </div>
    </div>
    """


def get_player_info_html(nationality, club, value, wage, flag_url=None, club_logo_url=None):
    """Generate player info card HTML with flag and club logo"""
    flag_html = f'<img src="{flag_url}" style="width: 24px; height: 16px; vertical-align: middle; margin-right: 5px;" onerror="this.style.display=\'none\'">' if flag_url else "🌍"
    club_logo_html = f'<img src="{club_logo_url}" style="width: 24px; height: 24px; vertical-align: middle; margin-right: 5px;" onerror="this.style.display=\'none\'">' if club_logo_url else "🏟️"
    
    return f"""
    <div class="info-card">
        <p>{flag_html} <b>Nationality:</b> {nationality}</p>
        <p>{club_logo_html} <b>Club:</b> {club}</p>
        <p>💰 <b>Value:</b> {value}</p>
        <p>💵 <b>Wage:</b> {wage}</p>
    </div>
    """


def get_top_player_html(medal, name, stat, subtitle=None):
    """Generate top player card HTML"""
    subtitle_html = f"<br><small>{subtitle}</small>" if subtitle else ""
    return f"""
    <div class="top-player-card">
        {medal} <b>{name}</b> - {stat}{subtitle_html}
    </div>
    """
