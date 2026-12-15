+++
title = "Heat and water"
description = "How district heating and water work for a German Stadtwerk: AVBFernwärmeV price clauses, FFVAV metering, the WPG, CO2 costs, and what the stack covers."
weight = 15
updated = 2026-12-15
[extra]
group = "Background"
short = "Heat & water"
+++

Many Stadtwerke supply **district heating** (*Fernwärme*) and **drinking water** besides
electricity and gas. Both are local monopolies with their own laws and their own
bills. In this stack, `mako` bills heat and water in the same engine as electricity and gas,
`pipegrid` calculates heat networks, and `metering` provides the quantities for heating cost
allocation in rented buildings.

## How is district heating different from electricity and gas?

District heating has no market communication and no supplier switch. The network operator
is usually also the supplier, so contract, meter and bill sit with one company. It is
regulated mainly through supply conditions (**AVBFernwärmeV**), metering and billing rules
(**FFVAV**) and the heat planning act (**WPG**), not through unbundling and BNetzA
processes.

By **31 December 2026**, heat meters must be readable remotely (§ 3 FFVAV); from 2027
customers receive monthly consumption information. The [regulatory calendar](@/docs/roadmap.md)
lists such dates with the members they affect.

## What must a district heating price clause contain?

Under § 24 Abs. 4 AVBFernwärmeV, a price change clause must reflect both the **cost of
generating and supplying the heat** (cost element) and the **conditions on the heat market**
(market element). The supplier must state the clause's factors clearly and completely.
A typical working price clause takes the form `AP = AP0 × (a + b·K/K0 + c·M/M0)`, with a
cost index K, a market index M and weights that sum to one.

**In the stack:** `mako` bills a heat working price that is linked to one index. The bill
line states the formula with its figures. A missing index value is flagged, never silently
replaced by a fixed price. Clauses with several weighted indices, as in the form above, are
not modelled.

## What does a district heating bill show?

A heat bill in `mako` can carry a monthly basic price, a capacity price per kW
(annual or monthly) and a working price per kWh. Besides these prices it shows:

- **CO₂ cost.** Under the CO₂ cost allocation act (**CO2KostAufG**), a heat supplier states
  the CO₂ cost it bore for the delivered heat. A fully renewable network states zero.
- **Renewable share.** The bill states the share of renewable energy in the delivered heat.
- **VAT by period.** District heating carries 19 % VAT. The temporary 7 % rate
  (1 October 2022 to 31 March 2024) is applied by delivery period, and a billing period
  that crosses a rate change is flagged for splitting.

Every bill is also issued as an EN 16931 e-invoice.

## What does the heat planning act require of heat networks?

The Wärmeplanungsgesetz (WPG) requires heat networks to draw at least **30 % of their heat
from renewable sources or unavoidable waste heat by 2030** and **80 % by 2040** (§ 29 WPG).
For existing networks, operators must also draw up a plan for this transformation (§ 32 WPG).
Planning that transformation starts with the network itself: which supply temperature each
consumer still needs, and where pressure and temperature fall short.

**In the stack:** `pipegrid` calculates steady-state flow in district heating and gas
networks, radial or meshed: pressures, mass flows, temperatures and heat losses. It solves a
year of hours in one call, reads networks written by pandapipes, and runs from Rust and
Python. For each hour it finds the lowest supply temperature at which every consumer is still
served, and the consumer that sets it; for a schedule already in use it names the hours and
consumers with the smallest temperature and pressure margins.

## How are heating costs split in a rented building?

In a building with central heating, the heating cost ordinance (**HeizkostenV**) splits
heating and hot-water costs between tenants. Between 50 and 70 % follow measured consumption,
and the rest follows floor area or volume. Tenants with remotely readable meters receive
monthly consumption information.

**In the stack:** `metering` calculates each user's exact share of a heating or hot-water cost
pool, the heat for central hot water, the monthly consumption information and whether an
estimate is permitted. Every function cites its clause.

## How is drinking water billed?

Water supply follows its own supply conditions (**AVBWasserV**). Drinking water carries the
reduced VAT rate of 7 %. Wastewater is often a public-law municipal fee, split into a fee
for wastewater (measured as fresh water minus deductions) and one for rainwater (measured by
sealed area).

**In the stack:** `mako` bills water as its own division: fresh water, metered deductions
such as a garden meter, and the split wastewater fee. A public-law fee is kept apart from the
taxable supply on the bill.

## Where do heat pumps belong?

A heat pump is billed and controlled as an electricity customer: § 14a EnWG lets the grid
operator limit it in exchange for lower grid charges. See
[Grid, metering and flexibility](@/docs/grid-flexibility.md) for the control chain and `ems`
for the home that runs it.

## What does the stack not cover?

- Operating a heat network: plant scheduling and supply temperature control.
- Price clauses with several weighted indices.
- The monthly consumption information that district heating customers receive under the
  FFVAV, produced from the supplier's own meter data.
