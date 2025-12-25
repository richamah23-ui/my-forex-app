import pandas as pd

def detect_sd_zones(df):
    # Calculate body size and ATR for imbalance detection
    df['body'] = abs(df['Close'] - df['Open'])
    df['atr'] = df['body'].rolling(window=14).mean()
    
    zones = []
    # Loop through data to find 'Leg-out' candles
    for i in range(2, len(df)):
        if df['Close'].iloc[i] > df['Open'].iloc[i] + (df['atr'].iloc[i] * 2):
            # Demand Zone found
            zones.append({'type': 'DEMAND', 'top': df['High'].iloc[i-1], 'bottom': df['Low'].iloc[i-1], 'time': df.index[i-1]})
        elif df['Open'].iloc[i] > df['Close'].iloc[i] + (df['atr'].iloc[i] * 2):
            # Supply Zone found
            zones.append({'type': 'SUPPLY', 'top': df['High'].iloc[i-1], 'bottom': df['Low'].iloc[i-1], 'time': df.index[i-1]})
    return zones[-5:] # Return latest 5
