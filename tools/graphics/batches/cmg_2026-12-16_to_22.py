# CMG batch Wed 16 - Tue 22 Dec 2026 - drafts D15-D20 (Marketing ledger, approved by Chris 14 Dec "yes 1. &2.").
# Rebuilt 15 Dec 2026 after the 14 Dec render was lost with its container. Run from a folder holding assets/cmg-full-logo.png and assets/logo.png.
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from cmg_templates import steps, myth_fact, icon_hero, render

RAW = "https://raw.githubusercontent.com/chr1smg/cmg-social/main/graphics/"
N = '#1B3461'; O = '#EF7329'
FOOTLINE = "\n\nGas Safe Reg 917962 · CIPHE Reg 129130 · 01204 961827"
def ic(p): return f"<svg width='58' height='58' viewBox='0 0 40 40' fill='none' stroke='{O}' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'>{p}</svg>"
def big(p): return f"<svg width='128' height='128' viewBox='0 0 40 40' fill='none' stroke='{N}' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'>{p}</svg>"

P = []
def add(i, slot, style, name, html, title, caption):
    P.append(dict(id=i, slot=slot, page="cmg", title=title, image=name + '.jpg', imageUrl=RAW + name + '.jpg',
                  caption=caption.strip() + FOOTLINE, style=style, blocked="", _html=html))

GAUGE = "<circle cx='20' cy='22' r='13'/><line x1='20' y1='22' x2='27' y2='15'/><line x1='20' y1='5' x2='20' y2='9'/>"
NOISE = "<path d='M8 16 v8 h6 l8 6 V10 l-8 6z'/><path d='M27 15 q4 5 0 10'/><path d='M31 11 q8 9 0 18'/>"
CODE = "<rect x='7' y='10' width='26' height='18' rx='3'/><path d='M14 19 h12'/><path d='M20 31 v4'/>"
FLAME = "<path d='M20 5 C26 13 30 17 30 24 a10 10 0 0 1-20 0 c0-5 3-8 5-11 c1 4 3 5 5 6 c0-5-1-9 0-14z'/>"

# D15 Wed 16 Dec 09:45 - icon hero
add(155, "2026-12-16 09:45", "icon", "d15_icon_signs_before_cold",
    icon_hero("BEFORE THE COLD", "3 Signs To Act On<br>Before It Stops", big(FLAME), [
        (ic(GAUGE), "<b>Pressure</b> keeps dropping and you keep topping it up"),
        (ic(NOISE), "<b>New noises</b> like banging, whistling or gurgling"),
        (ic(CODE), "<b>Fault codes</b> that clear with a reset, then come back")]),
    "CMG — icon: 3 signs to act on before the cold",
    """Cold weeks are when a struggling boiler gives up. Three signs worth acting on now, before it stops altogether:
1. The pressure gauge keeps dropping and you keep topping it up. Water is going somewhere.
2. New noises, like banging, whistling or gurgling, that were not there last winter.
3. Fault codes or lockouts that clear with a reset, then come back.
None of these fix themselves, and they are easier to deal with while the boiler is still running. If you smell gas, ring the National Gas Emergency line on 0800 111 999.
Book a repair visit at www.cmghp.co.uk/book/repair""")

# D16 Thu 17 Dec 10:00 - myth vs fact
add(156, "2026-12-17 10:00", "myth", "d16_myth_working_no_service",
    myth_fact("MYTH OR FACT", "If It Works, It Does<br>Not Need A Service",
        "The boiler comes on and the house is warm, so there is nothing to check.",
        "A boiler can run and still not be burning <b>safely or cleanly</b>. A service checks the burner, seals, flue gases and safety devices.",
        "You get the record on the day, and a reminder when the next one is due."),
    "CMG — myth: if it works it does not need a service",
    """Myth: if my boiler is working, it does not need a service.
Fact: a boiler can run and still not be burning safely or cleanly. On a service I take the casing off, check the burner, the heat exchanger, the seals and the condensate trap, and test the flue gases. Then I check the gas pressures, the safety devices and the controls. You get the record on the day, and I remind you when the next one is due.
Book a boiler service at www.cmghp.co.uk/book/service""")

# D17 Fri 18 Dec 09:30 - steps
add(157, "2026-12-18 09:30", "steps", "d17_steps_bleed_radiator",
    steps("DO IT YOURSELF", "Cold At The Top?<br>Bleed The Radiator", [
        ("1", "<b>Heating off</b> and let the radiators cool.", 0),
        ("2", "<b>Cloth under the bleed valve</b>, open it a quarter turn with a radiator key.", 0),
        ("3", "<b>Close it</b> when the hissing stops and water appears.", 0),
        ("4", "<b>Check the boiler pressure</b> and top up the way your manual shows.", 0),
        ("!", "Bleeding the same one every week, or pressure keeps falling? Stop there. That is a fault worth finding.", 1)], "DIY"),
    "CMG — steps: bleeding a radiator",
    """Radiator cold at the top and warm at the bottom? That is usually air, and you can let it out yourself.
1. Turn the heating off and let the radiators cool.
2. Hold a cloth under the bleed valve at the top corner and open it slowly with a radiator key, about a quarter turn.
3. When the hissing stops and water appears, close it.
4. Check the pressure gauge on the boiler. If it has dropped below what your manual says, top it up the way the manual shows.
If you are bleeding the same radiator every week, or the pressure keeps falling, stop there. That points to a fault worth finding. Book a repair at www.cmghp.co.uk/book/repair""")

CAL = "<rect x='7' y='9' width='26' height='24' rx='3'/><path d='M7 16 h26'/><path d='M14 5 v7 M26 5 v7'/>"
STOP = "<circle cx='20' cy='20' r='6'/><path d='M20 6 v8 M20 26 v8 M6 20 h8 M26 20 h8'/>"
PIPE = "<path d='M6 14 h20 a6 6 0 0 1 6 6 v14'/><path d='M6 24 h14 a2 2 0 0 1 2 2 v8'/>"
KEY = "<circle cx='13' cy='20' r='6'/><path d='M19 20 h15 M29 20 v5 M33 20 v4'/>"
HOUSE = "<path d='M6 20 L20 8 L34 20'/><path d='M10 17 V33 H30 V17'/><rect x='17' y='24' width='6' height='9'/>"
TANK = "<rect x='12' y='6' width='16' height='28' rx='7'/><path d='M20 34 v4'/><circle cx='20' cy='14' r='2'/>"
VALVE = "<path d='M8 22 h24'/><rect x='16' y='16' width='8' height='12' rx='2'/><path d='M20 16 V9 M15 9 h10'/>"
DOC = "<rect x='10' y='6' width='20' height='28' rx='2'/><path d='M15 14 h10 M15 20 h10 M15 26 h6'/>"

# D18 Mon 21 Dec 10:00 - icon hero (badge)
add(158, "2026-12-21 10:00", "icon", "d18_icon_unvented_cylinders",
    icon_hero("UNVENTED CYLINDERS", "Mains Pressure Hot Water?<br>Check It Every Year", big(TANK), [
        (ic(VALVE), "<b>Expansion vessel</b> checked and recharged"),
        (ic(STOP), "<b>Safety valves</b> and discharge pipe tested"),
        (ic(DOC), "<b>Written report</b> on the day")]),
    "CMG — icon: unvented cylinders",
    """If your hot water comes from a tall cylinder at mains pressure, usually in an airing cupboard or loft, that is an unvented cylinder, and it needs checking every year. It is a different ticket from my gas registration: I hold the NICEIC Unvented Hot Water Storage Systems certificate, in compliance with G3 of the Building Regulations.
On a service I check and recharge the expansion vessel, test the safety valves, check the discharge pipework and give you a written report on the day. Water running from the pipe outside is a fault rather than a service, so book a repair for that.
Book a cylinder service at www.cmghp.co.uk/book/cylinder""")

# D19 Sat 19 Dec 10:00 - steps (explainer)
add(159, "2026-12-19 10:00", "steps", "d19_steps_going_away_christmas",
    steps("BEFORE YOU LOCK UP", "Going Away<br>For Christmas?", [
        ("1", "<b>Heating on low or frost</b>, not off, so the pipes do not freeze.", 0),
        ("2", "<b>Find your stopcock</b> and check it turns.", 0),
        ("3", "<b>Lag pipes</b> in the loft, garage or on outside walls.", 0),
        ("4", "<b>Leave someone a key</b> and your number.", 0),
        ("!", "A burst pipe in an empty house can run for days before anyone knows.", 1)], "CHRISTMAS"),
    "CMG — steps: going away for Christmas",
    """Going away over Christmas? Four things to do before you lock up:
1. Leave the heating on a low or frost setting rather than off, so the pipes do not freeze.
2. Find your stopcock and check it turns, so whoever looks after the house can shut the water off.
3. Lag any pipes in the loft, the garage or on outside walls.
4. Leave someone a key and your number.
A burst pipe in an empty house can run for days before anyone knows. If your boiler is playing up before you go, book a repair at www.cmghp.co.uk/book/repair""")

# D20 Tue 22 Dec 10:00 - icon hero
add(160, "2026-12-22 10:00", "icon", "d20_icon_where_is_stopcock",
    icon_hero("KNOW YOUR HOME", "Where Is<br>Your Stopcock?", big(STOP), [
        (ic(PIPE), "<b>Under the kitchen sink</b>, by the front door or under the stairs"),
        (ic(KEY), "<b>Turn it off and on</b> once, so you know it works"),
        (ic(HOUSE), "<b>Seized?</b> Do not force it. Get it sorted before the frost")]),
    "CMG — icon: where is your stopcock",
    """Do you know where your stopcock is? If a pipe bursts it is the one thing that stops the water, and most people only go looking for it once the ceiling is wet.
It is usually under the kitchen sink, by the front door or under the stairs, where the water main comes in. Find it now and turn it off and back on once. If it will not move, do not force it, as an old stopcock can snap. A seized stopcock is worth sorting before the frost, not during it.
Book a visit at www.cmghp.co.uk/book""")

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'
    print(json.dumps(render({p['image'][:-4]: p['_html'] for p in P}, outdir=out, workdir='.'), indent=1))
    json.dump([{k: v for k, v in p.items() if k != '_html'} for p in P], open(os.path.join(out, 'rows.json'), 'w'), indent=1, ensure_ascii=False)
