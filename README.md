<div align="center">

# `Shantanu Anantwar`

**I build things that read messy real-world signals and return clean, typed answers.**

Regulatory filings · Election data · Fund NAVs · A car that drives itself

<br>

[![nse-xbrl](https://img.shields.io/pypi/v/nse-xbrl?label=nse-xbrl&labelColor=0d1117&color=3b82f6&logo=pypi&logoColor=white)](https://pypi.org/project/nse-xbrl/)
[![mutualfund](https://img.shields.io/pypi/v/mutualfund?label=mutualfund&labelColor=0d1117&color=3b82f6&logo=pypi&logoColor=white)](https://pypi.org/project/mutualfund/)
[![Python](https://img.shields.io/badge/python-3.9+-0d1117?logo=python&logoColor=white&labelColor=0d1117&color=eab308)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-0d1117?labelColor=0d1117&color=22c55e)](https://opensource.org/licenses/MIT)

</div>

---

```python
>>> import shantanu as me

>>> me.focus
['financial data infrastructure', 'public-data platforms', 'autonomous systems']

>>> me.thesis
"India's most useful data is public — and almost unusable.
 Filings in XBRL nobody parses, NAVs in a semicolon-delimited dump,
 seventy years of election results locked in PDFs.
 I turn those into libraries and platforms."

>>> me.shipping()
[Package('nse-xbrl'), Package('mutualfund'), Site('anantsons.com'), Site('polonomics.in')]
```

<br>

## `01` — Open source

Two libraries that exist because the data they parse had no good Python front door.

<table>
<tr>
<td width="50%" valign="top">

### 📄 [`nse-xbrl`](https://pypi.org/project/nse-xbrl/)

**NSE Integrated Filings → typed Python.**

Since 2024 NSE-listed companies file results in the `IFIndAs`
XBRL taxonomy. `nsepython` and `jugaad-data` predate it and
don't parse it — so everyone hand-rolls their own tag mapping.

This does it for you: ~100 line items, namespace aliasing across
`in-bse-fin` / `in-capmkt` / `in-ind-as`, and the four-context
(`OneD` / `FourD` / `OneI` / `PY_I`) structure every filing uses.

```python
from nse_xbrl import FilingResult

r = FilingResult.from_xbrl(xml, symbol="RELIANCE")
r.q_revenue, r.q_pat, r.q_ebitda
```

`pip install nse-xbrl`

</td>
<td width="50%" valign="top">

### 📈 [`mutualfund`](https://pypi.org/project/mutualfund/)

**Every Indian MF NAV, in one call.**

AMFI publishes the latest NAV of ~14,000 schemes as a single
quirky semicolon-delimited text file, and each fund house's
profile as a server-rendered page. Free, public, unpleasant.

Dependency-light, no API key, no login, no cookies — parsed into
clean typed objects.

```python
import mutualfund as mf

mf.get_nav(119018)                      # -> 1186.883
mf.get_amc_profile("ICICI Prudential")  # sponsor, trustees, …
```

`pip install mutualfund`

</td>
</tr>
</table>

<br>

## `02` — In production

<table>
<tr>
<td width="50%" valign="top">

### 🌐 [anantsons.com](https://anantsons.com)

**Market intelligence platform.**

A single surface for Indian markets — equity, IPO and mutual
funds — pulling NSE, BSE, NFO, MCX and CDS into one live view.
The libraries above are the plumbing underneath it.

`Equity` · `IPO` · `Mutual Funds` · `live`

</td>
<td width="50%" valign="top">

### 🗳️ [polonomics.in](https://polonomics.in)

**Where Indian politics meets the economy.**

Every Lok Sabha election since 1952 and Vidhan Sabha results
for every state, joined against GDP, inflation and 1,400+
economic indicators — with interactive constituency maps.

`1,200+ indicators` · `45+ years` · `30+ parties` · `100+ policies`

</td>
</tr>
</table>

<br>

## `03` — Off the screen

<div align="center">
<img src="assets/av-baja.jpg" width="620" alt="Autonomous Baja ATV, car A19, SAE BAJA India 2026 — camera mounted on the roll cage, drive-by-wire actuation and control electronics on the passenger side" />
</div>

### 🏎️ Self-driving Baja ATV — `A19`

Everything above is software that never leaves the rack. This one had to work
outdoors, on dirt, with something heavy attached to it.

An off-road Baja buggy converted to autonomous operation for **SAE BAJA India 2026**:
roll-cage-mounted perception camera, drive-by-wire steering, throttle and braking,
and an onboard compute + control stack driving the vehicle around the course with
nobody in the seat.

> **▶ [Watch it drive itself](https://drive.google.com/file/d/11IyAzc393JxNhcHM4aNpPADcf9kUXFIU/view)**

<sub>Perception · control loop · actuator integration · full-scale vehicle safety envelope</sub>

<br>

## `04` — Toolbox

<div align="center">

![Python](https://img.shields.io/badge/Python-0d1117?style=for-the-badge&logo=python&logoColor=eab308)
![Pandas](https://img.shields.io/badge/Pandas-0d1117?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-0d1117?style=for-the-badge&logo=numpy&logoColor=4d77cf)
![OpenCV](https://img.shields.io/badge/OpenCV-0d1117?style=for-the-badge&logo=opencv&logoColor=5c3ee8)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0d1117?style=for-the-badge&logo=postgresql&logoColor=4169e1)
![JavaScript](https://img.shields.io/badge/JavaScript-0d1117?style=for-the-badge&logo=javascript&logoColor=f7df1e)
![Git](https://img.shields.io/badge/Git-0d1117?style=for-the-badge&logo=git&logoColor=f05032)
![Linux](https://img.shields.io/badge/Linux-0d1117?style=for-the-badge&logo=linux&logoColor=fcc624)

</div>

<div align="center">

[![nse-xbrl downloads](https://img.shields.io/pypi/dm/nse-xbrl?label=nse-xbrl%20installs&labelColor=0d1117&color=3b82f6)](https://pypi.org/project/nse-xbrl/)
[![mutualfund downloads](https://img.shields.io/pypi/dm/mutualfund?label=mutualfund%20installs&labelColor=0d1117&color=3b82f6)](https://pypi.org/project/mutualfund/)
[![stars](https://img.shields.io/github/stars/ShantanuAnant?label=stars&labelColor=0d1117&color=eab308)](https://github.com/ShantanuAnant)

</div>

<br>

## `05` — Say hello

```python
>>> me.contact
{'github': 'ShantanuAnant', 'email': 'shantanuar28@gmail.com'}

>>> me.open_to
['data infrastructure', 'quant & fintech tooling', 'autonomous systems']
```

<div align="center">
<br>
<sub><i>Public data should be one <code>pip install</code> away.</i></sub>
</div>
