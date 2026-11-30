from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Water Jug Problem</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --neon-blue: #00d8ff;
      --neon-electric: #0088ff;
      --metallic-light: #bae6fd;
      --metallic-mid: #38bdf8;
      --metallic-dark: #032b44;
      --glass-bg: rgba(4, 24, 48, 0.42);
      --glass-border: rgba(0, 216, 255, 0.32);
      --glass-highlight: rgba(186, 230, 253, 0.55);
      --text-primary: #f0f9ff;
      --text-secondary: #bae6fd;
      --text-muted: #7dd3fc;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
      background: #020b18;
      min-height: 100vh;
      color: var(--text-primary);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding: 44px 18px 60px;
      position: relative;
      overflow-x: hidden;
    }

    /* Deep Ocean Metallic Water Background */
    .water-bg {
      position: fixed;
      inset: 0;
      z-index: -3;
      background:
        radial-gradient(ellipse at 50% 0%, rgba(0, 216, 255, 0.28) 0%, transparent 60%),
        radial-gradient(ellipse at 20% 80%, rgba(0, 119, 255, 0.25) 0%, transparent 55%),
        radial-gradient(ellipse at 85% 65%, rgba(14, 165, 233, 0.22) 0%, transparent 50%),
        linear-gradient(180deg, #021024 0%, #05264c 48%, #020c1b 100%);
    }

    /* Animated Caustic Water Light Layers */
    .caustics {
      position: fixed;
      inset: -20%;
      z-index: -2;
      background-image:
        radial-gradient(circle at 30% 35%, rgba(0, 216, 255, 0.14) 0%, transparent 35%),
        radial-gradient(circle at 70% 45%, rgba(56, 189, 248, 0.14) 0%, transparent 38%),
        radial-gradient(circle at 45% 75%, rgba(0, 136, 255, 0.12) 0%, transparent 40%);
      filter: blur(28px);
      animation: waterDrift 14s ease-in-out infinite alternate;
      pointer-events: none;
    }

    @keyframes waterDrift {
      0% { transform: translate(0, 0) scale(1) rotate(0deg); }
      50% { transform: translate(-2%, 2%) scale(1.05) rotate(2deg); }
      100% { transform: translate(2%, -2%) scale(1.02) rotate(-2deg); }
    }

    /* Animated Water Waves at Bottom */
    .waves-wrap {
      position: fixed;
      left: 0;
      right: 0;
      bottom: 0;
      height: 210px;
      z-index: -2;
      pointer-events: none;
      overflow: hidden;
      opacity: 0.55;
    }
    .wave-svg {
      position: absolute;
      bottom: 0;
      left: 0;
      width: 200%;
      height: 100%;
    }
    .wave-1 { animation: waveSlide 12s linear infinite; opacity: 0.55; }
    .wave-2 { animation: waveSlide 18s linear infinite reverse; opacity: 0.4; bottom: -10px; }

    @keyframes waveSlide {
      0% { transform: translateX(0); }
      100% { transform: translateX(-50%); }
    }

    #water-canvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: -1;
      pointer-events: none;
    }

    /* Header */
    .header {
      text-align: center;
      margin-bottom: 30px;
      max-width: 600px;
    }
    .badge-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 15px;
      border-radius: 999px;
      background: linear-gradient(135deg, rgba(0, 216, 255, 0.14), rgba(0, 119, 255, 0.14));
      border: 1px solid rgba(0, 216, 255, 0.45);
      box-shadow: 0 0 18px rgba(0, 216, 255, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.3);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      font-size: 0.74rem;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--neon-blue);
      text-shadow: 0 0 10px rgba(0, 216, 255, 0.65);
      margin-bottom: 14px;
    }
    h1 {
      font-size: 2.45rem;
      font-weight: 700;
      letter-spacing: -0.025em;
      background: linear-gradient(180deg, #ffffff 0%, #bae6fd 42%, #00d8ff 72%, #0284c7 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 0 18px rgba(0, 216, 255, 0.4));
      margin-bottom: 8px;
    }
    .subtitle {
      font-size: 0.94rem;
      color: var(--text-secondary);
      font-weight: 400;
      line-height: 1.5;
      opacity: 0.9;
    }

    /* Neon + Glassmorphism Card */
    .card {
      position: relative;
      background: linear-gradient(145deg, rgba(8, 38, 72, 0.56), rgba(3, 18, 38, 0.62));
      border: 1px solid var(--glass-border);
      border-top-color: var(--glass-highlight);
      border-left-color: rgba(0, 216, 255, 0.45);
      border-radius: 22px;
      padding: 28px;
      width: 100%;
      max-width: 580px;
      margin-bottom: 22px;
      backdrop-filter: blur(24px) saturate(180%);
      -webkit-backdrop-filter: blur(24px) saturate(180%);
      box-shadow:
        0 20px 55px rgba(0, 8, 24, 0.7),
        0 0 28px rgba(0, 216, 255, 0.18),
        inset 0 1px 1px rgba(255, 255, 255, 0.28),
        inset 0 0 22px rgba(0, 216, 255, 0.07);
      transition: transform 0.25s ease, box-shadow 0.25s ease;
    }
    .card:hover {
      box-shadow:
        0 24px 60px rgba(0, 8, 24, 0.78),
        0 0 36px rgba(0, 216, 255, 0.28),
        inset 0 1px 1px rgba(255, 255, 255, 0.34),
        inset 0 0 26px rgba(0, 216, 255, 0.1);
    }

    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 20px;
    }
    .card h2 {
      font-size: 1.05rem;
      font-weight: 600;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      gap: 8px;
      margin: 0;
      text-shadow: 0 0 12px rgba(0, 216, 255, 0.35);
    }

    /* Metallic Neon Inputs */
    .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
    .input-group {
      background: linear-gradient(145deg, rgba(3, 19, 38, 0.72), rgba(7, 32, 61, 0.55));
      border: 1px solid rgba(0, 216, 255, 0.24);
      border-top-color: rgba(186, 230, 253, 0.32);
      border-radius: 14px;
      padding: 12px 14px;
      box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.45);
      transition: border-color 0.2s, box-shadow 0.2s, background 0.2s;
    }
    .input-group:focus-within {
      border-color: var(--neon-blue);
      background: rgba(4, 24, 48, 0.85);
      box-shadow:
        0 0 16px rgba(0, 216, 255, 0.35),
        inset 0 2px 6px rgba(0, 0, 0, 0.45);
    }
    label {
      font-size: 0.73rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
      display: block;
      margin-bottom: 6px;
    }
    input[type=number] {
      width: 100%;
      border: none;
      background: transparent;
      color: #ffffff;
      font-family: inherit;
      font-size: 1.22rem;
      font-weight: 600;
      outline: none;
      text-shadow: 0 0 8px rgba(0, 216, 255, 0.35);
    }

    /* Metallic Neon Button */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 100%;
      margin-top: 22px;
      padding: 14px 20px;
      border-radius: 14px;
      border: 1px solid rgba(186, 230, 253, 0.55);
      background: linear-gradient(135deg, #00d8ff 0%, #0077ff 48%, #024ea2 100%);
      color: #ffffff;
      font-family: inherit;
      font-size: 0.98rem;
      font-weight: 700;
      letter-spacing: 0.02em;
      cursor: pointer;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.45);
      box-shadow:
        0 0 24px rgba(0, 216, 255, 0.45),
        0 10px 25px -5px rgba(0, 119, 255, 0.55),
        inset 0 1px 1px rgba(255, 255, 255, 0.6);
      transition: transform 0.18s ease, box-shadow 0.18s ease, filter 0.18s ease;
    }
    .btn:hover {
      transform: translateY(-1px);
      filter: brightness(1.1);
      box-shadow:
        0 0 34px rgba(0, 216, 255, 0.7),
        0 14px 30px -5px rgba(0, 136, 255, 0.65),
        inset 0 1px 1px rgba(255, 255, 255, 0.75);
    }
    .btn:active { transform: translateY(0); }
    .btn:disabled { opacity: 0.5; cursor: default; transform: none; }

    .btn-secondary {
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.12), rgba(0, 119, 255, 0.16));
      border: 1px solid rgba(0, 216, 255, 0.38);
      box-shadow: 0 0 16px rgba(0, 216, 255, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.25);
      margin-top: 16px;
    }
    .btn-secondary:hover {
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.22), rgba(0, 119, 255, 0.26));
      box-shadow: 0 0 24px rgba(0, 216, 255, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.35);
    }

    /* Jugs Visual */
    .jugs-row {
      display: flex;
      justify-content: center;
      gap: 52px;
      margin: 22px 0 26px;
    }
    .jug-wrap {
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .jug-label {
      font-size: 0.92rem;
      font-weight: 600;
      color: var(--metallic-light);
      margin-bottom: 10px;
      letter-spacing: 0.03em;
      text-shadow: 0 0 10px rgba(0, 216, 255, 0.4);
    }
    .jug-outer {
      position: relative;
      width: 98px;
      height: 152px;
      background: linear-gradient(160deg, rgba(255, 255, 255, 0.09), rgba(0, 136, 255, 0.06));
      border: 2px solid rgba(0, 216, 255, 0.5);
      border-top: 1px solid rgba(186, 230, 253, 0.3);
      border-radius: 8px 8px 22px 22px;
      overflow: hidden;
      box-shadow:
        0 0 24px rgba(0, 216, 255, 0.25),
        inset 0 0 24px rgba(0, 216, 255, 0.12),
        0 14px 30px rgba(0, 0, 0, 0.45);
    }
    /* Metallic Glass Reflection */
    .jug-outer::after {
      content: '';
      position: absolute;
      top: 6px; left: 9px; bottom: 10px;
      width: 10px;
      border-radius: 999px;
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.35), rgba(0, 216, 255, 0.04));
      z-index: 3;
      pointer-events: none;
    }
    .jug-water {
      position: absolute;
      bottom: 0; left: 0; right: 0;
      background: linear-gradient(180deg, #00f0ff 0%, #00a8ff 45%, #0055cc 100%);
      box-shadow: 0 -6px 22px rgba(0, 216, 255, 0.7);
      transition: height 0.55s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    .jug-water::before {
      content: '';
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 4px;
      background: rgba(255, 255, 255, 0.72);
      box-shadow: 0 0 10px #00f0ff;
    }
    .jug-text {
      position: absolute;
      width: 100%;
      text-align: center;
      top: 50%;
      transform: translateY(-50%);
      font-weight: 700;
      font-size: 1.4rem;
      z-index: 4;
      color: #ffffff;
      text-shadow: 0 0 12px rgba(0, 216, 255, 0.8), 0 2px 6px rgba(0, 0, 0, 0.75);
    }
    .jug-meta {
      display: flex;
      gap: 8px;
      margin-top: 12px;
      font-size: 0.76rem;
      color: var(--text-secondary);
    }
    .meta-chip {
      padding: 4px 10px;
      border-radius: 8px;
      background: rgba(0, 216, 255, 0.08);
      border: 1px solid rgba(0, 216, 255, 0.25);
      box-shadow: 0 0 10px rgba(0, 216, 255, 0.1);
    }
    .meta-chip strong { color: var(--neon-blue); }

    /* Operations */
    .section-title {
      font-size: 0.82rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
      margin-bottom: 12px;
    }
    .ops-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }
    .op-btn {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 11px 12px;
      border-radius: 12px;
      border: 1px solid rgba(0, 216, 255, 0.22);
      background: linear-gradient(145deg, rgba(6, 30, 58, 0.55), rgba(3, 18, 38, 0.65));
      color: var(--text-secondary);
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 500;
      cursor: pointer;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.1);
      transition: all 0.2s ease;
      text-align: left;
    }
    .op-btn:hover {
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.2), rgba(0, 119, 255, 0.22));
      border-color: var(--neon-blue);
      color: #ffffff;
      box-shadow: 0 0 18px rgba(0, 216, 255, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.25);
      transform: translateY(-1px);
    }
    .op-btn:active { transform: translateY(0); }
    .op-btn.demo-active {
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.35), rgba(0, 119, 255, 0.38));
      border-color: #00f0ff;
      color: #ffffff;
      box-shadow: 0 0 24px rgba(0, 216, 255, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.35);
      transform: scale(1.02);
    }

    /* Demo Banner & Action Row */
    .demo-guide {
      display: none;
      padding: 13px 16px;
      border-radius: 14px;
      background: linear-gradient(135deg, rgba(0, 216, 255, 0.14), rgba(0, 119, 255, 0.18));
      border: 1px solid rgba(0, 216, 255, 0.45);
      margin-bottom: 16px;
      font-size: 0.88rem;
      color: var(--text-primary);
      box-shadow: 0 0 20px rgba(0, 216, 255, 0.2);
      line-height: 1.45;
    }
    .demo-guide strong { color: var(--neon-blue); }

    /* Preset Demo Cards & Speed Controls */
    .preset-section {
      margin-top: 18px;
      margin-bottom: 8px;
    }
    .preset-title {
      font-size: 0.78rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .preset-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
    }
    .preset-card {
      background: linear-gradient(145deg, rgba(3, 19, 38, 0.75), rgba(7, 32, 61, 0.6));
      border: 1px solid rgba(0, 216, 255, 0.25);
      border-radius: 12px;
      padding: 10px 11px;
      cursor: pointer;
      text-align: left;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }
    .preset-card:hover, .preset-card.active {
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.18), rgba(0, 119, 255, 0.22));
      border-color: var(--neon-blue);
      box-shadow: 0 0 16px rgba(0, 216, 255, 0.3);
      transform: translateY(-1px);
    }
    .preset-name {
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--text-primary);
    }
    .preset-desc {
      font-size: 0.72rem;
      color: var(--text-muted);
      line-height: 1.35;
    }
    .preset-badge {
      display: inline-block;
      font-size: 0.68rem;
      font-weight: 600;
      color: var(--neon-blue);
      margin-top: 2px;
    }

    .speed-control {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 14px;
      padding: 10px 14px;
      border-radius: 12px;
      background: rgba(3, 19, 38, 0.55);
      border: 1px solid rgba(0, 216, 255, 0.2);
    }
    .speed-label {
      font-size: 0.78rem;
      font-weight: 600;
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .speed-buttons {
      display: flex;
      gap: 6px;
    }
    .speed-btn {
      padding: 4px 10px;
      border-radius: 8px;
      border: 1px solid rgba(0, 216, 255, 0.25);
      background: rgba(0, 216, 255, 0.08);
      color: var(--text-secondary);
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .speed-btn:hover, .speed-btn.active {
      background: linear-gradient(135deg, rgba(0, 216, 255, 0.3), rgba(0, 119, 255, 0.35));
      border-color: var(--neon-blue);
      color: #ffffff;
      box-shadow: 0 0 10px rgba(0, 216, 255, 0.3);
    }

    .demo-controls-bar {
      display: flex;
      gap: 8px;
      margin-top: 10px;
      margin-bottom: 14px;
    }
    .demo-ctrl-btn {
      flex: 1;
      padding: 8px 12px;
      border-radius: 10px;
      border: 1px solid rgba(0, 216, 255, 0.3);
      background: rgba(0, 216, 255, 0.1);
      color: var(--text-primary);
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: all 0.2s ease;
    }
    .demo-ctrl-btn:hover {
      background: rgba(0, 216, 255, 0.22);
      border-color: var(--neon-blue);
      box-shadow: 0 0 12px rgba(0, 216, 255, 0.25);
    }

    .btn-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-top: 18px;
    }
    .btn-row .btn { margin-top: 0; }

    .replay-prompt {
      display: none;
      margin-top: 16px;
      padding: 16px;
      border-radius: 16px;
      background: linear-gradient(145deg, rgba(0, 216, 255, 0.12), rgba(16, 185, 129, 0.14));
      border: 1px solid rgba(0, 216, 255, 0.45);
      text-align: center;
      box-shadow: 0 0 22px rgba(0, 216, 255, 0.22);
    }
    .replay-prompt p {
      font-size: 0.95rem;
      font-weight: 600;
      color: var(--text-primary);
      margin-bottom: 12px;
    }
    .op-num {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 23px;
      height: 23px;
      border-radius: 7px;
      background: linear-gradient(135deg, rgba(0, 216, 255, 0.28), rgba(0, 119, 255, 0.28));
      border: 1px solid rgba(0, 216, 255, 0.45);
      color: var(--neon-blue);
      font-weight: 700;
      font-size: 0.75rem;
      flex-shrink: 0;
      box-shadow: 0 0 10px rgba(0, 216, 255, 0.28);
    }

    /* Status & Steps */
    .status-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }
    .status-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 13px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
    }
    .status-playing {
      background: rgba(0, 216, 255, 0.14);
      border: 1px solid rgba(0, 216, 255, 0.45);
      color: var(--neon-blue);
      box-shadow: 0 0 14px rgba(0, 216, 255, 0.25);
    }
    .status-won {
      background: rgba(16, 185, 129, 0.2);
      border: 1px solid rgba(52, 211, 153, 0.55);
      color: #6ee7b7;
      box-shadow: 0 0 16px rgba(52, 211, 153, 0.35);
    }
    .steps-counter {
      font-size: 0.82rem;
      color: var(--text-muted);
      font-weight: 500;
    }
    .steps-counter strong {
      color: var(--neon-blue);
      text-shadow: 0 0 8px rgba(0, 216, 255, 0.5);
    }

    #winner-banner {
      display: none;
      text-align: center;
      padding: 14px 16px;
      border-radius: 14px;
      background: linear-gradient(135deg, rgba(0, 216, 255, 0.18), rgba(16, 185, 129, 0.24));
      border: 1px solid rgba(52, 211, 153, 0.55);
      margin-bottom: 18px;
      font-size: 0.98rem;
      color: #a7f3d0;
      font-weight: 600;
      box-shadow: 0 0 24px rgba(52, 211, 153, 0.3);
    }

    /* Log */
    #log {
      max-height: 200px;
      overflow-y: auto;
      font-size: 0.82rem;
      line-height: 1.65;
      padding-right: 4px;
    }
    #log::-webkit-scrollbar { width: 5px; }
    #log::-webkit-scrollbar-track { background: transparent; }
    #log::-webkit-scrollbar-thumb { background: rgba(0, 216, 255, 0.3); border-radius: 999px; }
    .log-entry {
      padding: 7px 11px;
      margin-bottom: 6px;
      border-radius: 10px;
      background: rgba(0, 216, 255, 0.05);
      border: 1px solid rgba(0, 216, 255, 0.16);
    }
    .log-entry.success {
      color: #6ee7b7;
      border-color: rgba(52, 211, 153, 0.35);
      background: rgba(16, 185, 129, 0.1);
      box-shadow: 0 0 12px rgba(16, 185, 129, 0.15);
    }
    .log-entry.info { color: var(--text-secondary); }
    .log-entry.warn { color: #fde047; border-color: rgba(250, 204, 21, 0.3); }

    .footer-credits {
      margin-top: 14px;
      margin-bottom: 10px;
      text-align: center;
      padding: 14px 26px;
      border-radius: 16px;
      background: linear-gradient(145deg, rgba(8, 38, 72, 0.52), rgba(3, 18, 38, 0.6));
      border: 1px solid rgba(0, 216, 255, 0.28);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      box-shadow: 0 0 20px rgba(0, 216, 255, 0.14);
      color: var(--text-secondary);
      font-size: 0.9rem;
      line-height: 1.6;
    }
    .footer-credits .dev-label {
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-muted);
      margin-bottom: 4px;
    }
    .footer-credits .dev-names {
      font-weight: 600;
      color: var(--text-primary);
      text-shadow: 0 0 10px rgba(0, 216, 255, 0.4);
    }

    @media (max-width: 520px) {
      .grid2, .ops-grid { grid-template-columns: 1fr; }
      .jugs-row { gap: 28px; }
    }

    /* Decorative Floating Neon-Glass Jugs */
    .deco-jugs {
      position: fixed;
      inset: 0;
      z-index: -1;
      pointer-events: none;
      overflow: hidden;
    }
    .deco-jug {
      position: absolute;
      filter: drop-shadow(0 0 18px rgba(0, 216, 255, 0.35));
      opacity: 0.42;
      animation: floatJug 9s ease-in-out infinite alternate;
    }
    .deco-jug-1 {
      top: 12%;
      left: 6%;
      width: 110px;
      transform: rotate(-10deg);
      animation-duration: 10s;
    }
    .deco-jug-2 {
      top: 18%;
      right: 7%;
      width: 130px;
      transform: rotate(12deg);
      animation-duration: 12s;
      animation-delay: -3s;
    }
    .deco-jug-3 {
      bottom: 14%;
      left: 9%;
      width: 95px;
      transform: rotate(8deg);
      opacity: 0.34;
      animation-duration: 11s;
      animation-delay: -6s;
    }
    .deco-jug-4 {
      bottom: 12%;
      right: 8%;
      width: 115px;
      transform: rotate(-14deg);
      opacity: 0.38;
      animation-duration: 13s;
      animation-delay: -4s;
    }

    @keyframes floatJug {
      0% { transform: translateY(0px) rotate(var(--rot, 0deg)); }
      100% { transform: translateY(-18px) rotate(calc(var(--rot, 0deg) + 4deg)); }
    }
    .deco-jug-1 { --rot: -10deg; }
    .deco-jug-2 { --rot: 12deg; }
    .deco-jug-3 { --rot: 8deg; }
    .deco-jug-4 { --rot: -14deg; }

    @media (max-width: 900px) {
      .deco-jug { opacity: 0.18; }
      .deco-jug-1, .deco-jug-3 { left: -20px; }
      .deco-jug-2, .deco-jug-4 { right: -20px; }
    }
  </style>
</head>
<body>
  <div class="water-bg"></div>
  <div class="caustics"></div>
  <div class="waves-wrap">
    <svg class="wave-svg wave-1" viewBox="0 0 1440 200" preserveAspectRatio="none">
      <path fill="rgba(0, 180, 255, 0.16)" d="M0,96L60,112C120,128,240,160,360,154.7C480,149,600,107,720,96C840,85,960,107,1080,122.7C1200,139,1320,149,1380,154.7L1440,160L1440,200L0,200Z"/>
    </svg>
    <svg class="wave-svg wave-2" viewBox="0 0 1440 200" preserveAspectRatio="none">
      <path fill="rgba(0, 216, 255, 0.12)" d="M0,128L80,117.3C160,107,320,85,480,96C640,107,800,149,960,154.7C1120,160,1280,128,1360,112L1440,96L1440,200L0,200Z"/>
    </svg>
  </div>
  <canvas id="water-canvas"></canvas>

  <!-- Decorative Floating Neon Glass Jugs -->
  <div class="deco-jugs" aria-hidden="true">
    <svg class="deco-jug deco-jug-1" viewBox="0 0 120 150" fill="none">
      <defs>
        <linearGradient id="jugWater1" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.75"/>
          <stop offset="100%" stop-color="#0055cc" stop-opacity="0.85"/>
        </linearGradient>
        <clipPath id="jugClip1">
          <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z"/>
        </clipPath>
      </defs>
      <path d="M84 46 C104 46 108 88 86 96" stroke="#00d8ff" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
      <path d="M22 24 L28 32 L82 32 L88 24" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/>
      <g clip-path="url(#jugClip1)">
        <rect x="20" y="76" width="72" height="64" fill="url(#jugWater1)"/>
        <path d="M20 76 Q38 70 55 76 T92 76" stroke="#ffffff" stroke-width="2" opacity="0.7"/>
      </g>
      <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z" fill="rgba(0,216,255,0.06)" stroke="#00d8ff" stroke-width="2.5"/>
      <line x1="33" y1="42" x2="31" y2="120" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.28"/>
    </svg>

    <svg class="deco-jug deco-jug-2" viewBox="0 0 120 150" fill="none">
      <defs>
        <linearGradient id="jugWater2" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.75"/>
          <stop offset="100%" stop-color="#024ea2" stop-opacity="0.85"/>
        </linearGradient>
        <clipPath id="jugClip2">
          <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z"/>
        </clipPath>
      </defs>
      <path d="M84 46 C104 46 108 88 86 96" stroke="#38bdf8" stroke-width="5" stroke-linecap="round" opacity="0.75"/>
      <path d="M22 24 L28 32 L82 32 L88 24" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/>
      <g clip-path="url(#jugClip2)">
        <rect x="20" y="54" width="72" height="86" fill="url(#jugWater2)"/>
        <path d="M20 54 Q38 48 55 54 T92 54" stroke="#ffffff" stroke-width="2" opacity="0.7"/>
      </g>
      <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z" fill="rgba(0,216,255,0.06)" stroke="#00d8ff" stroke-width="2.5"/>
      <line x1="33" y1="42" x2="31" y2="120" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.28"/>
    </svg>

    <svg class="deco-jug deco-jug-3" viewBox="0 0 120 150" fill="none">
      <defs>
        <clipPath id="jugClip3">
          <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z"/>
        </clipPath>
      </defs>
      <path d="M84 46 C104 46 108 88 86 96" stroke="#00d8ff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
      <path d="M22 24 L28 32 L82 32 L88 24" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/>
      <g clip-path="url(#jugClip3)">
        <rect x="20" y="94" width="72" height="46" fill="url(#jugWater1)"/>
        <path d="M20 94 Q38 89 55 94 T92 94" stroke="#ffffff" stroke-width="2" opacity="0.65"/>
      </g>
      <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z" fill="rgba(0,216,255,0.05)" stroke="#38bdf8" stroke-width="2.5"/>
      <line x1="33" y1="42" x2="31" y2="120" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.25"/>
    </svg>

    <svg class="deco-jug deco-jug-4" viewBox="0 0 120 150" fill="none">
      <defs>
        <clipPath id="jugClip4">
          <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z"/>
        </clipPath>
      </defs>
      <path d="M84 46 C104 46 108 88 86 96" stroke="#00d8ff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>
      <path d="M22 24 L28 32 L82 32 L88 24" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/>
      <g clip-path="url(#jugClip4)">
        <rect x="20" y="66" width="72" height="74" fill="url(#jugWater2)"/>
        <path d="M20 66 Q38 61 55 66 T92 66" stroke="#ffffff" stroke-width="2" opacity="0.65"/>
      </g>
      <path d="M28 32 L82 32 L88 122 C88 130 81 136 73 136 L37 136 C29 136 22 130 22 122 Z" fill="rgba(0,216,255,0.05)" stroke="#00d8ff" stroke-width="2.5"/>
      <line x1="33" y1="42" x2="31" y2="120" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.25"/>
    </svg>
  </div>

  <div class="header">
    <h1>Water Jug Problem</h1>
    <p class="subtitle">Configure jug capacities and reach the target water levels using minimal state transitions.</p>
  </div>

  <!-- Setup card -->
  <div class="card" id="setup-card">
    <div class="card-header">
      <h2>⚙️ Puzzle Configuration</h2>
    </div>
    <div class="grid2">
      <div class="input-group">
        <label>Jug A Capacity</label>
        <input type="number" id="a" value="4" min="1"/>
      </div>
      <div class="input-group">
        <label>Jug B Capacity</label>
        <input type="number" id="b" value="3" min="1"/>
      </div>
      <div class="input-group">
        <label>Jug A Initial</label>
        <input type="number" id="ai" value="0" min="0"/>
      </div>
      <div class="input-group">
        <label>Jug B Initial</label>
        <input type="number" id="bi" value="0" min="0"/>
      </div>
      <div class="input-group">
        <label>Jug A Target</label>
        <input type="number" id="af" value="2" min="0"/>
      </div>
      <div class="input-group">
        <label>Jug B Target</label>
        <input type="number" id="bf" value="0" min="0"/>
      </div>
    </div>
    <div class="preset-section">
      <div class="preset-title">⚡ Select a Pre-Defined Demo to Explain:</div>
      <div class="preset-grid">
        <div class="preset-card active" onclick="loadPreset(0)">
          <span class="preset-name">Classic Die Hard</span>
          <span class="preset-desc">Capacities: 4L & 3L</span>
          <span class="preset-badge">🎯 Goal: 2L in A (6 steps)</span>
        </div>
        <div class="preset-card" onclick="loadPreset(1)">
          <span class="preset-name">Quick 4-Step</span>
          <span class="preset-desc">Capacities: 5L & 3L</span>
          <span class="preset-badge">🎯 Goal: 4L in A (4 steps)</span>
        </div>
        <div class="preset-card" onclick="loadPreset(2)">
          <span class="preset-name">Advanced Challenge</span>
          <span class="preset-desc">Capacities: 5L & 4L</span>
          <span class="preset-badge">🎯 Goal: 2L in A (8 steps)</span>
        </div>
      </div>
    </div>

    <div class="speed-control">
      <span class="speed-label">⏱️ Demo Explanation Speed:</span>
      <div class="speed-buttons">
        <button type="button" class="speed-btn" onclick="setSpeed(3200, this)">🐢 Very Slow (3.2s)</button>
        <button type="button" class="speed-btn active" onclick="setSpeed(2200, this)">🚶 Relaxed (2.2s)</button>
        <button type="button" class="speed-btn" onclick="setSpeed(1400, this)">⚡ Normal (1.4s)</button>
      </div>
    </div>

    <div class="btn-row">
      <button class="btn" onclick="startGame(false)">▶ Start Simulation</button>
      <button class="btn btn-secondary" style="margin-top:0" onclick="startGame(true)">🎬 Watch Step-by-Step Demo</button>
    </div>
  </div>

  <!-- Game card (hidden until started) -->
  <div class="card" id="game-card" style="display:none">
    <div id="winner-banner">🎉 Goal State Reached! Puzzle Solved!</div>
    <div id="demo-guide" class="demo-guide"></div>

    <div class="demo-controls-bar" id="demo-controls-bar" style="display:none">
      <button class="demo-ctrl-btn" id="pause-btn" onclick="togglePauseDemo()">⏸️ Pause Demo</button>
      <button class="demo-ctrl-btn" onclick="stepForwardDemo()">⏭️ Next Step</button>
      <button class="demo-ctrl-btn" onclick="stopDemoManual()">⏹️ Stop Demo</button>
    </div>
    <div class="status-row">
      <div id="status-badge" class="status-badge status-playing">● Active Simulation</div>
      <div class="steps-counter">Moves: <strong id="move-count">0</strong></div>
    </div>

    <div class="jugs-row">
      <div class="jug-wrap">
        <div class="jug-label">Jug A</div>
        <div class="jug-outer">
          <div class="jug-water" id="water-a" style="height:0%"></div>
          <div class="jug-text" id="text-a">0</div>
        </div>
        <div class="jug-meta">
          <span class="meta-chip">Cap <strong id="cap-a">?</strong></span>
          <span class="meta-chip">Goal <strong id="target-a">?</strong></span>
        </div>
      </div>
      <div class="jug-wrap">
        <div class="jug-label">Jug B</div>
        <div class="jug-outer">
          <div class="jug-water" id="water-b" style="height:0%"></div>
          <div class="jug-text" id="text-b">0</div>
        </div>
        <div class="jug-meta">
          <span class="meta-chip">Cap <strong id="cap-b">?</strong></span>
          <span class="meta-chip">Goal <strong id="target-b">?</strong></span>
        </div>
      </div>
    </div>

    <div class="section-title">Available Operations</div>
    <div class="ops-grid">
      <button class="op-btn" id="op-btn-1" onclick="doOp(1)"><span class="op-num">1</span>Fill Jug A completely</button>
      <button class="op-btn" id="op-btn-2" onclick="doOp(2)"><span class="op-num">2</span>Fill Jug B completely</button>
      <button class="op-btn" id="op-btn-3" onclick="doOp(3)"><span class="op-num">3</span>Empty Jug A</button>
      <button class="op-btn" id="op-btn-4" onclick="doOp(4)"><span class="op-num">4</span>Empty Jug B</button>
      <button class="op-btn" id="op-btn-5" onclick="doOp(5)"><span class="op-num">5</span>Pour A → B</button>
      <button class="op-btn" id="op-btn-6" onclick="doOp(6)"><span class="op-num">6</span>Pour B → A</button>
      <button class="op-btn" id="op-btn-7" onclick="doOp(7)"><span class="op-num">7</span>All of B → A</button>
      <button class="op-btn" id="op-btn-8" onclick="doOp(8)"><span class="op-num">8</span>All of A → B</button>
    </div>

    <div id="replay-prompt" class="replay-prompt">
      <p id="replay-title">Would you like to do it again?</p>
      <div class="btn-row" style="margin-top:0">
        <button class="btn" onclick="replayDemo()">🔁 Watch Demo Again</button>
        <button class="btn btn-secondary" onclick="tryYourself()">🎮 Try It Yourself</button>
      </div>
    </div>

    <div class="btn-row">
      <button class="btn btn-secondary" id="auto-demo-btn" onclick="runAutoDemo()">🎬 Auto Demo</button>
      <button class="btn btn-secondary" onclick="resetGame()">↩ Reconfigure Puzzle</button>
    </div>
  </div>

  <!-- Log card -->
  <div class="card" id="log-card" style="display:none">
    <div class="card-header" style="margin-bottom:14px;">
      <h2>📋 Transition History</h2>
    </div>
    <div id="log"></div>
  </div>

  <footer class="footer-credits">
    <div class="dev-label">developed by</div>
    <div class="dev-names">Abhishek<br>Ahamed<br>Gowtham</div>
  </footer>

  <script>
    // Animated Water Ripples & Rising Micro-Bubbles Canvas
    (function initWaterCanvas() {
      const canvas = document.getElementById('water-canvas');
      const ctx = canvas.getContext('2d');
      let w, h;

      function resize() {
        w = canvas.width = window.innerWidth;
        h = canvas.height = window.innerHeight;
      }
      window.addEventListener('resize', resize);
      resize();

      const bubbles = Array.from({ length: 34 }, () => ({
        x: Math.random() * w,
        y: Math.random() * h,
        r: 1.5 + Math.random() * 4,
        speed: 0.35 + Math.random() * 0.85,
        drift: (Math.random() - 0.5) * 0.4,
        alpha: 0.15 + Math.random() * 0.35
      }));

      const ripples = Array.from({ length: 5 }, (_, i) => ({
        x: Math.random() * w,
        y: Math.random() * h,
        r: i * 40,
        maxR: 160 + Math.random() * 120,
        alpha: 0.22
      }));

      function draw() {
        ctx.clearRect(0, 0, w, h);

        // Soft neon water ripples
        for (const rp of ripples) {
          rp.r += 0.55;
          if (rp.r > rp.maxR) {
            rp.r = 4;
            rp.x = Math.random() * w;
            rp.y = Math.random() * h;
          }
          const opacity = (1 - rp.r / rp.maxR) * 0.22;
          ctx.beginPath();
          ctx.arc(rp.x, rp.y, rp.r, 0, Math.PI * 2);
          ctx.strokeStyle = `rgba(0, 216, 255, ${opacity})`;
          ctx.lineWidth = 1.2;
          ctx.stroke();
        }

        // Rising luminous bubbles
        for (const b of bubbles) {
          b.y -= b.speed;
          b.x += b.drift + Math.sin(b.y * 0.02) * 0.25;
          if (b.y < -10) {
            b.y = h + 10;
            b.x = Math.random() * w;
          }
          ctx.beginPath();
          ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
          ctx.fillStyle = `rgba(186, 230, 253, ${b.alpha})`;
          ctx.fill();
          ctx.strokeStyle = `rgba(0, 216, 255, ${b.alpha + 0.15})`;
          ctx.lineWidth = 0.7;
          ctx.stroke();
        }

        requestAnimationFrame(draw);
      }
      draw();
    })();

    let state = {};
    let initialConfig = {};
    let moves = 0;
    let demoTimer = null;
    let isDemoRunning = false;

    const OP_NAMES = {
      1: 'Fill Jug A completely',
      2: 'Fill Jug B completely',
      3: 'Empty Jug A',
      4: 'Empty Jug B',
      5: 'Pour A → B (until B full or A empty)',
      6: 'Pour B → A (until A full or B empty)',
      7: 'Pour all of B → A',
      8: 'Pour all of A → B'
    };

    function clearHighlights() {
      for (let i = 1; i <= 8; i++) {
        const btn = document.getElementById('op-btn-' + i);
        if (btn) btn.classList.remove('demo-active');
      }
    }

    function stopDemo() {
      if (demoTimer) { clearTimeout(demoTimer); demoTimer = null; }
      isDemoRunning = false;
      clearHighlights();
    }

    function findShortestPath(a, b, startA, startB, targetA, targetB) {
      if (startA === targetA && startB === targetB) return [];
      const visited = new Set([`${startA},${startB}`]);
      const queue = [{ x: startA, y: startB, path: [] }];

      while (queue.length > 0) {
        const { x, y, path } = queue.shift();
        const nexts = [
          { op: 1, nx: a, ny: y },
          { op: 2, nx: x, ny: b },
          { op: 3, nx: 0, ny: y },
          { op: 4, nx: x, ny: 0 },
          { op: 5, nx: x - Math.min(x, b - y), ny: y + Math.min(x, b - y) },
          { op: 6, nx: x + Math.min(y, a - x), ny: y - Math.min(y, a - x) },
        ];
        if (x + y <= a && y > 0) nexts.push({ op: 7, nx: x + y, ny: 0 });
        if (x + y <= b && x > 0) nexts.push({ op: 8, nx: 0, ny: x + y });

        for (const { op, nx, ny } of nexts) {
          const key = `${nx},${ny}`;
          if (visited.has(key)) continue;
          visited.add(key);
          const nextPath = [...path, { op, fromX: x, fromY: y, toX: nx, toY: ny }];
          if (nx === targetA && ny === targetB) return nextPath;
          queue.push({ x: nx, y: ny, path: nextPath });
        }
      }
      return null;
    }

    function startGame(autoDemo = false) {
      stopDemo();
      const a  = +document.getElementById('a').value;
      const b  = +document.getElementById('b').value;
      const ai = +document.getElementById('ai').value;
      const bi = +document.getElementById('bi').value;
      const af = +document.getElementById('af').value;
      const bf = +document.getElementById('bf').value;

      fetch('/start', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({a, b, ai, bi, af, bf})
      })
      .then(r => r.json())
      .then(data => {
        if (data.error) { alert(data.error); return; }
        state = data;
        initialConfig = { a: data.a, b: data.b, ai: data.ai, bi: data.bi, af: data.af, bf: data.bf };
        moves = 0;
        document.getElementById('move-count').textContent = moves;
        document.getElementById('setup-card').style.display = 'none';
        document.getElementById('game-card').style.display = 'block';
        document.getElementById('log-card').style.display = 'block';
        document.getElementById('winner-banner').style.display = 'none';
        document.getElementById('replay-prompt').style.display = 'none';
        document.getElementById('demo-guide').style.display = 'none';
        document.getElementById('status-badge').textContent = '● Active Simulation';
        document.getElementById('status-badge').className = 'status-badge status-playing';
        document.getElementById('cap-a').textContent = data.a;
        document.getElementById('cap-b').textContent = data.b;
        document.getElementById('target-a').textContent = data.af;
        document.getElementById('target-b').textContent = data.bf;
        document.getElementById('log').innerHTML = '';
        updateJugs(data.ai, data.bi, data.a, data.b);
        addLog(`Initial state — Jug A: ${data.ai}, Jug B: ${data.bi}`, 'info');
        if (data.ai === data.af && data.bi === data.bf) {
          onSolved(false);
        } else if (autoDemo) {
          runAutoDemo();
        }
      });
    }

    function doOp(op, fromDemo = false) {
      if (isDemoRunning && !fromDemo) return Promise.resolve();
      return fetch('/op', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({op})
      })
      .then(r => r.json())
      .then(data => {
        if (data.error) { addLog('⚠ ' + data.error, 'warn'); return; }
        state = data;
        moves += 1;
        document.getElementById('move-count').textContent = moves;
        updateJugs(data.ai, data.bi, data.a, data.b);
        addLog(`Move #${moves} (Op ${op}: ${OP_NAMES[op]}) → Jug A: ${data.ai}, Jug B: ${data.bi}`, data.won ? 'success' : 'info');
        if (data.won) {
          onSolved(fromDemo);
        }
      });
    }

    function onSolved(wasDemo) {
      document.getElementById('winner-banner').style.display = 'block';
      document.getElementById('status-badge').textContent = '✓ Solved';
      document.getElementById('status-badge').className = 'status-badge status-won';
      document.getElementById('replay-title').textContent = wasDemo
        ? '🎉 Demo Complete! Would you like to do it again?'
        : '🎉 Puzzle Solved! Would you like to do it again?';
      document.getElementById('replay-prompt').style.display = 'block';
    }

    let demoSpeed = 2200;
    let isDemoPaused = false;
    let currentDemoPath = [];
    let currentDemoIndex = 0;

    const PRESETS = [
      { name: "Classic Die Hard", a: 4, b: 3, ai: 0, bi: 0, af: 2, bf: 0 },
      { name: "Quick 4-Step", a: 5, b: 3, ai: 0, bi: 0, af: 4, bf: 0 },
      { name: "Advanced Challenge", a: 5, b: 4, ai: 0, bi: 0, af: 2, bf: 0 }
    ];

    function loadPreset(idx) {
      const p = PRESETS[idx];
      document.getElementById('a').value = p.a;
      document.getElementById('b').value = p.b;
      document.getElementById('ai').value = p.ai;
      document.getElementById('bi').value = p.bi;
      document.getElementById('af').value = p.af;
      document.getElementById('bf').value = p.bf;

      const cards = document.querySelectorAll('.preset-card');
      cards.forEach((c, i) => {
        if (i === idx) c.classList.add('active');
        else c.classList.remove('active');
      });
    }

    function setSpeed(ms, btn) {
      demoSpeed = ms;
      const btns = document.querySelectorAll('.speed-btn');
      btns.forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
    }

    function togglePauseDemo() {
      if (!isDemoRunning) return;
      isDemoPaused = !isDemoPaused;
      const btn = document.getElementById('pause-btn');
      if (isDemoPaused) {
        if (demoTimer) { clearTimeout(demoTimer); demoTimer = null; }
        if (btn) btn.innerHTML = '▶️ Resume Demo';
        const guide = document.getElementById('demo-guide');
        if (guide) guide.innerHTML += ' &nbsp;<em>(Paused for explanation)</em>';
      } else {
        if (btn) btn.innerHTML = '⏸️ Pause Demo';
        runNextDemoStep();
      }
    }

    function stepForwardDemo() {
      if (!isDemoRunning) return;
      if (demoTimer) { clearTimeout(demoTimer); demoTimer = null; }
      isDemoPaused = true;
      const btn = document.getElementById('pause-btn');
      if (btn) btn.innerHTML = '▶️ Resume Demo';
      runSingleStep();
    }

    function stopDemoManual() {
      stopDemo();
      const ctrl = document.getElementById('demo-controls-bar');
      if (ctrl) ctrl.style.display = 'none';
      const guide = document.getElementById('demo-guide');
      if (guide) {
        guide.style.display = 'block';
        guide.innerHTML = '⏹️ Demo stopped. You can now try solving manually or pick another demo!';
      }
    }

    function runSingleStep() {
      if (currentDemoIndex >= currentDemoPath.length) {
        stopDemo();
        const ctrl = document.getElementById('demo-controls-bar');
        if (ctrl) ctrl.style.display = 'none';
        return;
      }
      const step = currentDemoPath[currentDemoIndex];
      clearHighlights();
      const btn = document.getElementById('op-btn-' + step.op);
      if (btn) btn.classList.add('demo-active');

      const guide = document.getElementById('demo-guide');
      guide.innerHTML = `🎬 <strong>Step ${currentDemoIndex + 1} of ${currentDemoPath.length}:</strong> Op ${step.op} — ${OP_NAMES[step.op]} &nbsp;|&nbsp; State: (${step.fromX}, ${step.fromY}) → <strong>(${step.toX}, ${step.toY})</strong>`;

      doOp(step.op, true).then(() => {
        currentDemoIndex += 1;
        if (currentDemoIndex >= currentDemoPath.length) {
          setTimeout(() => {
            clearHighlights();
            isDemoRunning = false;
            const ctrl = document.getElementById('demo-controls-bar');
            if (ctrl) ctrl.style.display = 'none';
          }, 600);
        }
      });
    }

    function runNextDemoStep() {
      if (!isDemoRunning || isDemoPaused) return;
      if (currentDemoIndex >= currentDemoPath.length) {
        stopDemo();
        const ctrl = document.getElementById('demo-controls-bar');
        if (ctrl) ctrl.style.display = 'none';
        return;
      }
      runSingleStep();
      if (currentDemoIndex < currentDemoPath.length) {
        demoTimer = setTimeout(runNextDemoStep, demoSpeed);
      }
    }

    function runAutoDemo() {
      stopDemo();
      const path = findShortestPath(state.a, state.b, state.ai, state.bi, state.af, state.bf);
      const guide = document.getElementById('demo-guide');
      const ctrl = document.getElementById('demo-controls-bar');
      if (path === null) {
        guide.style.display = 'block';
        guide.innerHTML = '⚠ <strong>No Solution Found:</strong> Target state (' + state.af + ', ' + state.bf + ') is unreachable from (' + state.ai + ', ' + state.bi + ') with capacities (' + state.a + ', ' + state.b + ').';
        return;
      }
      if (path.length === 0) {
        onSolved(true);
        return;
      }

      isDemoRunning = true;
      isDemoPaused = false;
      currentDemoPath = path;
      currentDemoIndex = 0;
      if (ctrl) ctrl.style.display = 'flex';
      const pauseBtn = document.getElementById('pause-btn');
      if (pauseBtn) pauseBtn.innerHTML = '⏸️ Pause Demo';

      guide.style.display = 'block';
      guide.innerHTML = `🎬 <strong>Step-by-Step Demo Starting</strong> — Found optimal solution in <strong>${path.length}</strong> moves. Speed: <strong>${(demoSpeed/1000).toFixed(1)}s</strong> per step.`;

      demoTimer = setTimeout(runNextDemoStep, Math.min(demoSpeed, 1200));
    }

    function replayDemo() {
      document.getElementById('a').value = initialConfig.a;
      document.getElementById('b').value = initialConfig.b;
      document.getElementById('ai').value = initialConfig.ai;
      document.getElementById('bi').value = initialConfig.bi;
      document.getElementById('af').value = initialConfig.af;
      document.getElementById('bf').value = initialConfig.bf;
      startGame(true);
    }

    function tryYourself() {
      document.getElementById('a').value = initialConfig.a;
      document.getElementById('b').value = initialConfig.b;
      document.getElementById('ai').value = initialConfig.ai;
      document.getElementById('bi').value = initialConfig.bi;
      document.getElementById('af').value = initialConfig.af;
      document.getElementById('bf').value = initialConfig.bf;
      startGame(false);
    }

    function resetGame() {
      stopDemo();
      fetch('/reset', {method:'POST'})
      .then(() => {
        document.getElementById('setup-card').style.display = 'block';
        document.getElementById('game-card').style.display = 'none';
        document.getElementById('log-card').style.display = 'none';
        document.getElementById('winner-banner').style.display = 'none';
        document.getElementById('replay-prompt').style.display = 'none';
        document.getElementById('demo-guide').style.display = 'none';
        document.getElementById('status-badge').textContent = '● Active Simulation';
        document.getElementById('status-badge').className = 'status-badge status-playing';
      });
    }

    function updateJugs(ai, bi, a, b) {
      const pctA = a > 0 ? Math.min(100, (ai / a * 100)) : 0;
      const pctB = b > 0 ? Math.min(100, (bi / b * 100)) : 0;
      document.getElementById('water-a').style.height = pctA + '%';
      document.getElementById('water-b').style.height = pctB + '%';
      document.getElementById('text-a').textContent = ai;
      document.getElementById('text-b').textContent = bi;
    }

    function addLog(msg, cls) {
      const log = document.getElementById('log');
      const div = document.createElement('div');
      div.className = 'log-entry ' + cls;
      div.textContent = msg;
      log.prepend(div);
    }
  </script>
</body>
</html>
"""

# In-memory session state
session = {}

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/start', methods=['POST'])
def start():
    data = request.json
    try:
        a, b = int(data['a']), int(data['b'])
        ai, bi = int(data['ai']), int(data['bi'])
        af, bf = int(data['af']), int(data['bf'])
    except (TypeError, ValueError, KeyError):
        return jsonify({"error": "Please enter valid integer values!"})

    # Validate
    if a < 1 or b < 1:
        return jsonify({"error": "Jug capacities must be at least 1!"})
    if ai < 0 or bi < 0 or af < 0 or bf < 0:
        return jsonify({"error": "Water amounts cannot be negative!"})
    if ai > a or bi > b:
        return jsonify({"error": "Initial water cannot exceed jug capacity!"})
    if af > a or bf > b:
        return jsonify({"error": "Target cannot exceed jug capacity!"})

    session.update({'a': a, 'b': b, 'ai': ai, 'bi': bi, 'af': af, 'bf': bf})
    won = (ai == af and bi == bf)
    return jsonify({**session, 'won': won})

@app.route('/op', methods=['POST'])
def operation():
    if not session:
        return jsonify({"error": "Game not started"})

    op = request.json['op']
    a, b = session['a'], session['b']
    ai, bi = session['ai'], session['bi']
    af, bf = session['af'], session['bf']

    if op == 1:   ai = a
    elif op == 2: bi = b
    elif op == 3: ai = 0
    elif op == 4: bi = 0
    elif op == 5:
        pour = min(ai, b - bi)
        ai -= pour
        bi += pour
    elif op == 6:
        pour = min(bi, a - ai)
        bi -= pour
        ai += pour
    elif op == 7:
        if ai + bi > a:
            return jsonify({"error": f"Cannot pour all of B ({bi}) into A ({ai}): exceeds Jug A capacity ({a})! Use Op 6 instead."})
        ai = ai + bi
        bi = 0
    elif op == 8:
        if ai + bi > b:
            return jsonify({"error": f"Cannot pour all of A ({ai}) into B ({bi}): exceeds Jug B capacity ({b})! Use Op 5 instead."})
        bi = bi + ai
        ai = 0

    session['ai'] = ai
    session['bi'] = bi
    won = (ai == af and bi == bf)
    return jsonify({**session, 'won': won})

@app.route('/reset', methods=['POST'])
def reset():
    session.clear()
    return jsonify({"ok": True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=False)
