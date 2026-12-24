+++
title = "Heat and water"
description = "How district heating and water work for a German Stadtwerk: AVBFernwärmeV price clauses, FFVAV metering, the WPG, CO2 costs, and what the stack covers."
weight = 15
updated = 2026-12-24
[extra]
group = "Background"
short = "Heat & water"
+++

District heating (*Fernwärme*) and drinking water are local monopolies with their own laws
and bills. In this stack, `mako` bills both in the same engine as electricity and gas,
`pipegrid` calculates heat networks, and `metering` splits heating costs in rented buildings.

## How is district heating different from electricity and gas?

District heating has no market communication and no supplier switch: the network operator
is usually the supplier, so contract, meter and bill sit with one company. It is regulated
through supply conditions (**AVBFernwärmeV**), metering and billing rules (**FFVAV**) and the
heat planning act (**WPG**), not through unbundling and BNetzA processes.

By **31 December 2026**, heat meters must be readable remotely (§ 3 FFVAV); from 2027
customers receive monthly consumption information. The [regulatory calendar](@/docs/roadmap.md)
lists such dates.

## What must a district heating price clause contain?

Under § 24 Abs. 4 AVBFernwärmeV, a price change clause must reflect both the **cost of
generating and supplying the heat** (cost element) and the **conditions on the heat market**
(market element), with its factors stated clearly and completely. A typical working price
clause takes the form `AP = AP0 × (a + b·K/K0 + c·M/M0)`, with a
cost index K, a market index M and weights that sum to one.

**In the stack:** `mako` bills a working price clause with one or more weighted cost and market
indices, adjustment dates and an index lag, and prints each step with its figures on the bill
line. A clause that misses the cost or the market element is refused, and a missing index value
refuses the bill, never replaced by a fixed price.

## What does a district heating bill show?

A heat bill in `mako` can carry a monthly basic price, a capacity price per kW
(annual or monthly) and a working price per kWh. Besides these prices it shows:

- **CO₂ cost** borne for the delivered heat (**CO2KostAufG**); zero for a fully renewable
  network.
- **Renewable share** of the delivered heat.
- **VAT by period:** 19 %, or 7 % for deliveries from 1 October 2022 to 31 March 2024; a
  billing period that crosses the change is flagged for splitting.

Every bill is also issued as an EN 16931 e-invoice.

## What does the heat planning act require of heat networks?

The Wärmeplanungsgesetz (WPG) requires heat networks to draw at least **30 % of their heat
from renewable sources or unavoidable waste heat by 2030** and **80 % by 2040** (§ 29 WPG).
Operators of existing networks must plan this transformation (§ 32 WPG), starting with the
supply temperature each consumer still needs.

**In the stack:** `pipegrid` calculates flow in radial or meshed district heating
and gas networks: pressures, mass flows, temperatures and heat losses, for a year of hours in
one call, from Rust or Python, on networks written by pandapipes. For each hour it finds the
lowest supply temperature that still serves every consumer and the consumer that sets it; for
a schedule in use it names the hours and consumers with the smallest temperature and pressure
margins. It also calculates how long a temperature change takes to reach each consumer, and
calibrates pipe roughness and heat loss from a few sensors.

## How are heating costs split in a rented building?

In a building with central heating, the heating cost ordinance (**HeizkostenV**) splits
heating and hot-water costs between tenants. Between 50 and 70 % follow measured consumption,
and the rest follows floor area or volume. Tenants with remotely readable meters receive
monthly consumption information.

**In the stack:** `metering` calculates each user's exact share of a heating or hot-water cost
pool, the monthly consumption information and whether an estimate is permitted, each citing
its clause.

## How is drinking water billed?

Water supply follows its own supply conditions (**AVBWasserV**), and drinking water carries
7 % VAT. Wastewater is often a public-law municipal fee, split into a fee for wastewater
(fresh water minus deductions) and one for rainwater (by sealed area).

**In the stack:** `mako` bills water as its own division: fresh water, metered deductions
such as a garden meter, and the split wastewater fee. A public-law fee is kept apart from the
taxable supply on the bill.

## Where do heat pumps belong?

A heat pump is billed and controlled as an electricity customer: § 14a EnWG lets the grid
operator limit it in exchange for lower grid charges. See
[§ 14a control of heat pumps](@/docs/grid-flexibility.md) for the control chain.

## What does the stack not cover?

- Operating a heat network: plant scheduling and supply temperature control.
- The monthly consumption information for district heating customers under the FFVAV.
