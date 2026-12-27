
CREATE OR REPLACE VIEW retail.retail_semantic.retail_metrics
WITH METRICS
LANGUAGE YAML
AS $$
version: 1.1

source: retail.retail_gold.fact_sales

joins:
  - name: product
    source: retail.retail_gold.dim_product
    on: source.product_id = product.product_id

  - name: calendar
    source: retail.retail_gold.dim_calendar
    on: source.transaction_date = calendar.date

  - name: customer
    source: retail.retail_gold.dim_customer
    on: source.customer_id = customer.customer_id

dimensions:
  - name: Transaction Date
    expr: calendar.date
    display_name: Transaction Date
    format:
      type: date
      date_format: year_month_day
    synonyms:
      - date
      - sale date
      - transaction day

  - name: Year
    expr: calendar.year
    display_name: Year

  - name: Quarter
    expr: calendar.quarter
    display_name: Quarter

  - name: Month Name
    expr: calendar.month_name
    display_name: Month
    synonyms:
      - month

  - name: Product Category
    expr: product.category
    display_name: Product Category
    synonyms:
      - category

  - name: Product Brand
    expr: product.brand
    display_name: Brand
    synonyms:
      - brand

  - name: Payment Mode
    expr: source.payment_mode
    display_name: Payment Mode
    synonyms:
      - payment method
      - payment type

  - name: Sales Channel
    expr: source.sales_channel
    display_name: Sales Channel
    synonyms:
      - channel

  - name: Stage Name
    expr: source.stage_name
    display_name: Opportunity Stage

  - name: Customer Type
    expr: customer.customer_type
    display_name: Customer Type
    synonyms:
      - customer segment
      - customer category

  - name: Customer Name
    expr: customer.customer_name
    display_name: Customer Name
    synonyms:
      - customer

  - name: Billing City
    expr: customer.billing_city
    display_name: City
    synonyms:
      - city
      - customer city

  - name: Billing State
    expr: customer.billing_state
    display_name: State
    synonyms:
      - state
      - customer state

  - name: Billing Country
    expr: customer.billing_country
    display_name: Country
    synonyms:
      - country
      - customer country

  - name: Industry
    expr: customer.industry
    display_name: Industry
    synonyms:
      - customer industry
      - sector

measures:
  - name: Transaction Count
    expr: COUNT(1)
    display_name: Transaction Count
    format:
      type: number
      decimal_places:
        type: exact
        places: 0
    synonyms:
      - transactions
      - count
      - order count

  - name: Total Revenue
    expr: SUM(amount)
    display_name: Total Revenue
    format:
      type: currency
      currency_code: USD
      decimal_places:
        type: exact
        places: 2
    synonyms:
      - revenue
      - sales
      - total sales

  - name: Total Quantity Sold
    expr: SUM(quantity)
    display_name: Total Quantity
    format:
      type: number
      decimal_places:
        type: exact
        places: 0
    synonyms:
      - quantity
      - units sold

  - name: Total Discount
    expr: SUM(discount_amount)
    display_name: Total Discount
    format:
      type: currency
      currency_code: USD
      decimal_places:
        type: exact
        places: 2
    synonyms:
      - discounts

  - name: Average Transaction Value
    expr: SUM(amount) / COUNT(1)
    display_name: Avg Transaction Value
    format:
      type: currency
      currency_code: USD
      decimal_places:
        type: exact
        places: 2
    synonyms:
      - avg revenue
      - average order value

  - name: Unique Customers
    expr: COUNT(DISTINCT customer.customer_id)
    display_name: Unique Customers
    format:
      type: number
      decimal_places:
        type: exact
        places: 0
    synonyms:
      - customer count
      - distinct customers
$$;
