# Flow Trading Simulation for Energy Spreads

## Business Context

You are a **Flow Trader** on a commodities trading desk.

### Your Role
- You receive client orders to buy or sell energy derivatives.
- Example product: the **crack spread** (price difference between crude oil and refined products like gasoline or diesel). Refiners use this instrument to protect their margin.

### The Client: A Refiner
- He buys crude oil and converts it into gasoline/diesel.
- Problem: oil prices constantly go up and down.
- His fear: his **refining margin** (his profit) could suddenly decrease.
- His request: he wants to **hedge** against this risk using financial products like the crack spread.

### Your Mission

1. **Simulate trading** these spreads using **futures contracts** (commitments to buy/sell at a future date)
2. **Manage positions** to capture **"roll yield"** (small gain made when rolling a contract at expiration)
3. **Control two main risks**:
   - **Basis risk**: the gap between local price and reference price
   - **Curve risk**: how the shape of the price curve evolves

## Objective and Deliverables

### General Objective

Simulate a "flow" trading strategy on energy spreads over one month.

This involves:
- Using a **futures curve** (prices at different expiry dates)
- Calculating **roll yield** (gain/loss when replacing an expiring contract with a new one)
- Applying basic **hedges** to protect the portfolio
- Optimizing **P&L** (Profit & Loss) under different market conditions (rising prices, falling prices, etc.)

### Expected Deliverables

| Deliverable | Description |
|-------------|-------------|
| Time series | Spread positions, futures prices, and daily P&L |
| Risk metrics | Basis exposure, curve sensitivity |
| Summary report | Total P&L, roll yield contribution, strategy efficiency |

## Key Challenges of Flow Trading on Energy Spreads

| Challenge | Simple Explanation |
|-----------|-------------------|
| **Roll Yield** | When your contract expires, you replace it with a new one. If the market is in contango (future price higher), you lose money. If the market is in backwardation (future price lower), you gain money. |
| **Basis Risk** | The price on your screen (futures) is never exactly the real price where you trade. This gap can move and make you lose or gain money. |
| **Curve Risk** | You trade multiple dates at once (e.g., crude for December, gasoline for January). If the shape of the price curve changes, your position can lose value. |
| **Daily P&L** | Each day, your gain/loss = (spread movement × notional) + roll gain/loss + funding costs. |
| **Attribution** | A crack spread is 3 products (crude, gasoline, diesel). To know why you gained or lost, you must track each product separately. |

## Assumptions and Conventions

### Market Data (Initial Prices)
| Product | Price | Unit |
|---------|-------|------|
| Crude Oil | $78.00 | /barrel |
| Gasoline | $2.50 | /gallon ($105/barrel) |
| Diesel | $3.00 | /gallon ($126/barrel) |

**Initial Crack Spread:** ~$16/barrel

### Spread Specifications
- **Type:** 3:2:1 Crack Spread
- **Contracts:** 10 contracts
- **Notional:** 10,000 barrels

### Simulation Parameters
- **Duration:** 21 trading days
- **Time step (Δt):** 1/252 (daily)

### Conventions
- Continuous compounding
- No slippage
- Risk-free rate (r): 2%

# Flow Trading Simulation for Energy Spreads

## Business Context

You are a **Flow Trader** on a commodities trading desk.

### Your Role
- You receive client orders to buy or sell energy derivatives.
- Example product: the **crack spread** (price difference between crude oil and refined products like gasoline or diesel). Refiners use this instrument to protect their margin.

### The Client: A Refiner
- He buys crude oil and converts it into gasoline/diesel.
- Problem: oil prices constantly go up and down.
- His fear: his **refining margin** (his profit) could suddenly decrease.
- His request: he wants to **hedge** against this risk using financial products like the crack spread.

### Your Mission

1. **Simulate trading** these spreads using **futures contracts** (commitments to buy/sell at a future date)
2. **Manage positions** to capture **"roll yield"** (small gain made when rolling a contract at expiration)
3. **Control two main risks**:
   - **Basis risk**: the gap between local price and reference price
   - **Curve risk**: how the shape of the price curve evolves

## Objective and Deliverables

### General Objective

Simulate a "flow" trading strategy on energy spreads over one month.

This involves:
- Using a **futures curve** (prices at different expiry dates)
- Calculating **roll yield** (gain/loss when replacing an expiring contract with a new one)
- Applying basic **hedges** to protect the portfolio
- Optimizing **P&L** (Profit & Loss) under different market conditions (rising prices, falling prices, etc.)

### Expected Deliverables

| Deliverable | Description |
|-------------|-------------|
| Time series | Spread positions, futures prices, and daily P&L |
| Risk metrics | Basis exposure, curve sensitivity |
| Summary report | Total P&L, roll yield contribution, strategy efficiency |

## Key Challenges of Flow Trading on Energy Spreads

| Challenge | Simple Explanation |
|-----------|-------------------|
| **Roll Yield** | When your contract expires, you replace it with a new one. If the market is in contango (future price higher), you lose money. If the market is in backwardation (future price lower), you gain money. |
| **Basis Risk** | The price on your screen (futures) is never exactly the real price where you trade. This gap can move and make you lose or gain money. |
| **Curve Risk** | You trade multiple dates at once (e.g., crude for December, gasoline for January). If the shape of the price curve changes, your position can lose value. |
| **Daily P&L** | Each day, your gain/loss = (spread movement × notional) + roll gain/loss + funding costs. |
| **Attribution** | A crack spread is 3 products (crude, gasoline, diesel). To know why you gained or lost, you must track each product separately. |

## Assumptions and Conventions

### Market Data (Initial Prices)

| Product | Price | Unit |
|---------|-------|------|
| Crude Oil | $78.00 | /barrel |
| Gasoline | $2.50 | /gallon ($105/barrel) |
| Diesel | $3.00 | /gallon ($126/barrel) |

**Initial Crack Spread:** ~$16/barrel

### Spread Specifications
- **Type:** 3:2:1 Crack Spread
- **Contracts:** 10 contracts
- **Notional:** 10,000 barrels

### Simulation Parameters
- **Duration:** 21 trading days
- **Time step (Δt):** 1/252 (daily)

### Conventions
- Continuous compounding
- No slippage
- Risk-free rate (r): 2%

## Synthetic Data Generation

### Why?

Before trading with real money, we need to simulate prices to test our strategy. Since we don't have real historical data, we generate it mathematically.

### The Model: GBM (Geometric Brownian Motion)

**Formula:**

Price_t = Price_{t-1} × exp[(μ - σ²/2) × Δt + σ × √Δt × Z]


**Parameters:**

| Parameter | Meaning | Value |
|-----------|---------|-------|
| μ (mu) | Average trend (drift) | 2% per year |
| σ_crude | Volatility - Crude | 25% |
| σ_gas | Volatility - Gasoline | 20% |
| σ_diesel | Volatility - Diesel | 18% |
| Δt | Time step | 1/252 (one trading day) |
| Z | Random shock | Normal distribution |

### Correlation Matrix (Cholesky Method)

Crude, gasoline, and diesel prices move together. We use a correlation matrix to link them:

| Correlation | Value |
|-------------|-------|
| Crude ↔ Gasoline | 0.8 |
| Crude ↔ Diesel | 0.8 |
| Gasoline ↔ Diesel | 0.8 |

### Multiple Scenarios

We simulate **5 different paths** to test our strategy under various market conditions:
- Path 1: Prices go up
- Path 2: Prices go down
- Path 3: Prices stay flat
- Path 4: Prices go up then down
- Path 5: Prices go down then up

## Simulation Results (Example)

| Metric | Value |
|--------|-------|
| Duration | 21 days |
| Final P&L | +$42,000 |
| Roll Yield Contribution | +3.2% (backwardation) |
| Sharpe Ratio | 1.4 |
| Basis Volatility (annualized) | 18% |

## Recommended Model

### Cost-of-Carry for Futures Curves

The cost-of-carry formula says: futures price = spot price + costs (storage, interest) - benefits (dividends). We use this to build the futures curve at different dates.

### Cholesky for Correlated Paths

A mathematical technique to generate correlated prices. Example: if crude goes up, gasoline has an 80% chance to go up too.

### Key Calculations

| Calculation | Formula | Explanation |
|-------------|---------|-------------|
| Daily Spread | (2×Gas + 1×Diesel)/3 - Crude | The refining margin each day |
| Roll Yield | (near - far) / near | Gain/loss when rolling a contract |
| Hedging | Adjust legs if basis > threshold | Protect against price gaps |# Structuring-Customized-Swing-Option-for-Gas-Hedging
