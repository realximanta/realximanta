"""Optional offline hero regeneration: pip install cairosvg pillow."""
from pathlib import Path
import math, io
import cairosvg
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
frames=[]
for i in range(64):
 t=2*math.pi*i/64
 pulse=.65+.25*math.sin(t)
 dots=''.join(f'<circle cx="{x+3*math.sin(t+j):.2f}" cy="{y-((i*1.25+j*17)%80):.2f}" r="{1.5+j%2*.6}" fill="#65e9bd" opacity="{.15+.65*math.sin(math.pi*((i*1.25+j*17)%80)/80):.2f}"/>' for j,(x,y) in enumerate([(510,210),(540,200),(570,220),(600,210),(630,200),(660,215)]))
 orbit=f'<circle cx="586" cy="130" r="94" fill="none" stroke="#52e6b7" stroke-width="1.5" stroke-dasharray="8 24" opacity=".55" transform="rotate({i*5.625} 586 130)"/>'
 s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="434" viewBox="0 0 720 260">
 <defs><linearGradient id="b" x2="1" y2="1"><stop stop-color="#0a1118"/><stop offset="1" stop-color="#10382f"/></linearGradient><radialGradient id="g"><stop stop-color="#32dfae" stop-opacity="{pulse*.32}"/><stop offset="1" stop-color="#32dfae" stop-opacity="0"/></radialGradient><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="#4be5b9" stroke-opacity=".07" fill="none"/></pattern></defs>
 <rect width="720" height="260" rx="12" fill="url(#b)"/><rect x="1" y="1" width="718" height="258" rx="12" fill="url(#grid)" stroke="#284940"/>
 <circle cx="586" cy="130" r="124" fill="url(#g)"/><circle cx="586" cy="130" r="84" fill="none" stroke="#3b8e78" opacity=".38"/>{orbit}{dots}
 <g transform="translate(530 66) scale(1.0)" stroke-linejoin="round"><path d="M55 132C4 112 5 79 29 53 44 35 46 20 40 3 69 19 76 42 68 65 88 55 96 36 94 20 129 59 132 107 55 132Z" stroke="#5cf0c2" stroke-width="2.8" fill="#2b9c7b" fill-opacity="{.1+pulse*.15}"/><path d="M56 123C30 111 33 90 49 76 59 65 62 54 59 45 81 67 74 82 70 88 88 82 94 71 95 65 110 91 93 113 56 123Z" fill="#5cf0c2" fill-opacity="{.16+pulse*.35}" stroke="#8affd4" stroke-width="1.1"/></g>
 <g font-family="DejaVu Sans, sans-serif"><text x="32" y="36" fill="#6de8c2" font-size="13" font-weight="bold" letter-spacing="2">X / INDEPENDENT BUILDER</text><text x="29" y="110" fill="#eaf7f3" font-size="65" font-weight="bold" letter-spacing="-3">XIMANTA</text><rect x="376" y="101" width="27" height="8" fill="#55e2bb" opacity="{pulse}"/><text x="32" y="146" fill="#bccdc9" font-size="21">From curiosity to working software.</text><text x="32" y="187" fill="#9bd5c7" font-size="13">ANDROID / AUTOMATION / OPEN SOURCE</text><path d="M32 207H440" stroke="#31554d"/><text x="32" y="234" fill="#62e5ba" font-size="13" letter-spacing="1">ASSAM, INDIA     •     XIMANTA.XYZ</text></g></svg>'''
 b=cairosvg.svg2png(bytestring=s.encode())
 frames.append(Image.open(io.BytesIO(b)).convert('RGB').quantize(colors=256))
frames[0].save(ROOT/'assets/hero.gif',save_all=True,append_images=frames[1:],duration=80,loop=0,optimize=True,disposal=1)
