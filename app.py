# # 


# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# from datetime import timedelta
# import warnings
# warnings.filterwarnings('ignore')

# st.set_page_config(
#     page_title="RFM Customer Analytics",
#     page_icon="📊",
#     layout="wide"
# )

# st.title("📊 RFM Customer Analytics Dashboard")

# # Auto load files directly from path
# RFM_PATH = '/home/nilesh/python/rfm_segmentation_results.csv'
# TXN_PATH = '/home/nilesh/python/transactions_cleaned.csv'

# @st.cache_data
# def load_data():
#     rfm = pd.read_csv(RFM_PATH)
#     txn = pd.read_csv(TXN_PATH)
#     txn['InvoiceDate'] = pd.to_datetime(txn['InvoiceDate'])
#     return rfm, txn

# try:
#     rfm, txn = load_data()
#     st.success(f"RFM loaded: {rfm.shape[0]} customers | Transactions loaded: {txn.shape[0]} rows")
# except Exception as e:
#     st.error(f"Error loading files: {e}")
#     st.stop()

# #Add Sidebar Navigation + Overview Page
# # Sidebar navigation
# st.sidebar.title("📊 Navigation")
# page = st.sidebar.radio("Go to", [
#     "🏠 Overview",
#     "👤 Customer Profile",
#     "📦 Segment Analysis",
#     "📅 Time Analysis"
# ])

# # ── OVERVIEW PAGE ──
# if page == "🏠 Overview":
#     st.header("🏠 Overview")

#     # Metric cards
#     col1, col2, col3, col4 = st.columns(4)
#     with col1:
#         st.metric("Total Customers", f"{len(rfm):,}")
#     with col2:
#         st.metric("Total Revenue", f"£{rfm['Monetary'].sum():,.0f}")
#     with col3:
#         champions = len(rfm[rfm['Segment'] == 'Champions'])
#         st.metric("Champions", f"{champions:,}",
#                   f"{champions/len(rfm)*100:.1f}% of base")
#     with col4:
#         at_risk = len(rfm[rfm['Segment'] == 'At Risk'])
#         st.metric("At Risk", f"{at_risk:,}",
#                   f"{at_risk/len(rfm)*100:.1f}% of base",
#                   delta_color="inverse")

#     st.markdown("---")

#     col1, col2 = st.columns(2)
#     with col1:
#         seg_count = rfm['Segment'].value_counts().reset_index()
#         seg_count.columns = ['Segment', 'Count']
#         fig = px.bar(seg_count, x='Segment', y='Count',
#                      title='Customers by Segment',
#                      color='Segment',
#                      color_discrete_sequence=px.colors.qualitative.Set2)
#         fig.update_layout(showlegend=False, xaxis_tickangle=45)
#         st.plotly_chart(fig, use_container_width=True)

#     with col2:
#         seg_rev = rfm.groupby('Segment')['Monetary'].sum().reset_index()
#         seg_rev.columns = ['Segment', 'Revenue']
#         fig2 = px.bar(seg_rev.sort_values('Revenue', ascending=False),
#                       x='Segment', y='Revenue',
#                       title='Revenue by Segment',
#                       color='Segment',
#                       color_discrete_sequence=px.colors.qualitative.Set2)
#         fig2.update_layout(showlegend=False, xaxis_tickangle=45)
#         st.plotly_chart(fig2, use_container_width=True)

#     # Segment table summary
#     st.subheader("Segment Summary Table")
#     seg_summary = rfm.groupby('Segment').agg(
#         Customers  = ('CustomerID', 'count'),
#         Avg_Recency    = ('Recency', 'mean'),
#         Avg_Frequency  = ('Frequency', 'mean'),
#         Avg_Monetary   = ('Monetary', 'mean'),
#         Total_Revenue  = ('Monetary', 'sum')
#     ).round(2).reset_index().sort_values('Total_Revenue', ascending=False)
#     st.dataframe(seg_summary, use_container_width=True)

# # Build the Customer Profile Page
# # ── CUSTOMER PROFILE PAGE ──
# elif page == "👤 Customer Profile":
#     st.header("👤 Customer Profile")

#     # Customer ID selector
#     customer_ids = sorted(rfm['CustomerID'].unique())
#     selected_id = st.selectbox("Select Customer ID", customer_ids)

#     # Get customer RFM data
#     customer = rfm[rfm['CustomerID'] == selected_id].iloc[0]
#     customer_txn = txn[txn['CustomerID'] == selected_id].copy()

#     # Segment color mapping
#     segment_colors = {
#         'Champions': '🟢', 'Loyal Customers': '🔵',
#         'At Risk': '🟠', 'Cant Lose Them': '🟡',
#         'New Customers': '🟣', 'Needs Attention': '🟤',
#         'Lost': '🔴', 'Potential Loyalists': '⚪'
#     }
#     seg = customer['Segment']
#     icon = segment_colors.get(seg, '⚪')

#     st.markdown(f"## {icon} Customer {int(selected_id)} — {seg}")
#     st.markdown("---")

#     # RFM Metric cards
#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1:
#         st.metric("Recency", f"{int(customer['Recency'])} days")
#     with col2:
#         st.metric("Frequency", f"{int(customer['Frequency'])} orders")
#     with col3:
#         st.metric("Monetary", f"£{customer['Monetary']:,.2f}")
#     with col4:
#         st.metric("RFM Score", customer['RFM_Score'])
#     with col5:
#         st.metric("Segment", seg)

#     st.markdown("---")

#     col1, col2 = st.columns(2)

#     # Peak buying month
#     with col1:
#         st.subheader("📅 Peak Buying Month")
#         monthly = customer_txn.groupby('MonthName')['TotalAmount'].sum()
#         month_order = ['January','February','March','April','May','June',
#                        'July','August','September','October','November','December']
#         monthly = monthly.reindex(month_order).dropna()
#         peak_month = monthly.idxmax()
#         fig = px.bar(monthly.reset_index(), x='MonthName', y='TotalAmount',
#                      title=f"Monthly Spend — Peak: {peak_month}",
#                      color='TotalAmount', color_continuous_scale='Teal')
#         fig.update_layout(xaxis_tickangle=45)
#         st.plotly_chart(fig, use_container_width=True)

#     # Purchase history timeline
#     with col2:
#         st.subheader("🕐 Purchase Timeline")
#         timeline = customer_txn.groupby('InvoiceDate')['TotalAmount'].sum().reset_index()
#         fig2 = px.scatter(timeline, x='InvoiceDate', y='TotalAmount',
#                           title="Purchase History",
#                           size='TotalAmount', color='TotalAmount',
#                           color_continuous_scale='Blues')
#         st.plotly_chart(fig2, use_container_width=True)

#     st.markdown("---")

#     col1, col2 = st.columns(2)

#     # Next purchase prediction
#     with col1:
#         st.subheader("🔮 Next Purchase Prediction")
#         avg_gap = customer_txn.sort_values('InvoiceDate')['InvoiceDate'].diff().dt.days.mean()
#         last_purchase = customer_txn['InvoiceDate'].max()

#         if pd.isna(avg_gap):
#             avg_gap = customer['Recency']

#         predicted_date = last_purchase + timedelta(days=int(avg_gap))

#         # Seasonal boost
#         peak_months = ['September', 'October', 'November']
#         predicted_month = predicted_date.strftime('%B')
#         seasonal_note = "🔥 Falls in peak season!" if predicted_month in peak_months else "📅 Normal period"

#         st.info(f"**Last Purchase:** {last_purchase.strftime('%d %b %Y')}")
#         st.info(f"**Avg Gap Between Purchases:** {int(avg_gap)} days")
#         st.success(f"**Predicted Next Purchase:** {predicted_date.strftime('%d %b %Y')}")
#         st.write(seasonal_note)

#     # When to recommend
#     with col2:
#         st.subheader("📣 When to Target This Customer")
#         peak_hour = customer_txn.groupby('Hour')['TotalAmount'].sum().idxmax()
#         peak_day  = customer_txn.groupby('DayOfWeek')['TotalAmount'].sum().idxmax()
#         peak_mon  = peak_month

#         st.success(f"**Best Day:** {peak_day}")
#         st.success(f"**Best Hour:** {int(peak_hour)}:00 - {int(peak_hour)+1}:00")
#         st.success(f"**Best Month:** {peak_mon}")

#         # Strategy based on segment
#         strategies = {
#             'Champions':          '🎯 Offer VIP rewards & early product access',
#             'Loyal Customers':    '💎 Upsell premium products & loyalty points',
#             'At Risk':            '⚠️ Send win-back campaign immediately',
#             'Cant Lose Them':     '🚨 Re-engage with personalized discount now',
#             'New Customers':      '👋 Send onboarding & second purchase incentive',
#             'Needs Attention':    '📧 Send targeted promotion to reactivate',
#             'Lost':               '💀 Last attempt win-back email campaign',
#             'Potential Loyalists':'📈 Offer frequency incentive to increase orders'
#         }
#         st.warning(f"**Strategy:** {strategies.get(seg, 'Monitor customer')}")
#     st.markdown("---")

#     # Products bought
#     st.subheader("🛒 Products This Customer Bought")
#     customer_products = customer_txn.groupby('Description').agg(
#         Times_Bought = ('Quantity', 'count'),
#         Total_Qty    = ('Quantity', 'sum'),
#         Total_Spent  = ('TotalAmount', 'sum')
#     ).reset_index().sort_values('Total_Spent', ascending=False)
#     st.dataframe(customer_products, use_container_width=True)

#     st.markdown("---")

#     # Product recommendations
#     st.subheader("🎯 Recommended Products for This Customer")
#     same_seg_customers = rfm[rfm['Segment'] == seg]['CustomerID'].tolist()
#     seg_txn = txn[txn['CustomerID'].isin(same_seg_customers)]
#     seg_products = seg_txn.groupby('Description')['Quantity'].sum().reset_index()
#     seg_products.columns = ['Description', 'Total_Qty']
#     already_bought = customer_txn['Description'].unique().tolist()
#     recommendations = seg_products[
#         ~seg_products['Description'].isin(already_bought)
#     ].sort_values('Total_Qty', ascending=False).head(10)

#     st.markdown(f"Top 10 products popular among **{seg}** customers that **Customer {int(selected_id)}** has never bought:")

#     col1, col2 = st.columns(2)
#     with col1:
#         st.dataframe(recommendations, use_container_width=True)
#     with col2:
#         fig = px.bar(recommendations, x='Total_Qty', y='Description',
#                      orientation='h',
#                      title=f'Top Recommended Products for {seg}',
#                      color='Total_Qty',
#                      color_continuous_scale='Teal')
#         fig.update_layout(yaxis={'categoryorder': 'total ascending'})
#         st.plotly_chart(fig, use_container_width=True)

# # ── SEGMENT ANALYSIS PAGE ──
# elif page == "📦 Segment Analysis":
#     st.header("📦 Segment Analysis")

#     # Segment filter
#     selected_seg = st.selectbox("Filter by Segment", ["All"] + sorted(rfm['Segment'].unique().tolist()))

#     if selected_seg != "All":
#         filtered = rfm[rfm['Segment'] == selected_seg]
#     else:
#         filtered = rfm.copy()

#     st.markdown(f"Showing **{len(filtered):,}** customers")
#     st.markdown("---")

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         st.metric("Avg Recency",   f"{filtered['Recency'].mean():.0f} days")
#     with col2:
#         st.metric("Avg Frequency", f"{filtered['Frequency'].mean():.1f} orders")
#     with col3:
#         st.metric("Avg Monetary",  f"£{filtered['Monetary'].mean():,.0f}")

#     st.markdown("---")

#     col1, col2 = st.columns(2)

#     # RFM Score distribution
#     with col1:
#         fig = px.histogram(filtered, x='RFM_Total',
#                            title='RFM Total Score Distribution',
#                            color_discrete_sequence=['#2ecc71'],
#                            nbins=15)
#         st.plotly_chart(fig, use_container_width=True)

#     # Monetary distribution
#     with col2:
#         fig2 = px.box(filtered, x='Segment', y='Monetary',
#                       title='Monetary Distribution by Segment',
#                       color='Segment',
#                       color_discrete_sequence=px.colors.qualitative.Set2)
#         fig2.update_layout(showlegend=False, xaxis_tickangle=45)
#         st.plotly_chart(fig2, use_container_width=True)

#     # RFM Heatmap
#     st.subheader("🔥 RFM Heatmap by Segment")
#     heatmap_data = rfm.groupby('Segment')[['R_Score','F_Score','M_Score']].mean().round(2)
#     fig3 = px.imshow(heatmap_data,
#                      text_auto=True,
#                      color_continuous_scale='RdYlGn',
#                      title='Average RFM Scores by Segment',
#                      aspect='auto')
#     st.plotly_chart(fig3, use_container_width=True)

#     # Customer table with download
#     st.subheader("📋 Customer List")
#     st.dataframe(filtered[['CustomerID','Recency','Frequency','Monetary',
#                             'R_Score','F_Score','M_Score','RFM_Score','Segment']],
#                  use_container_width=True)

#     # Download button
#     csv = filtered.to_csv(index=False).encode('utf-8')
#     st.download_button(
#         label="⬇️ Download Filtered Segment CSV",
#         data=csv,
#         file_name=f'segment_{selected_seg}.csv',
#         mime='text/csv'
#     )

# # ── TIME ANALYSIS PAGE ──
# elif page == "📅 Time Analysis":
#     st.header("📅 Time Analysis")

#     st.markdown("---")

#     # Monthly Revenue Trend
#     st.subheader("📈 Monthly Revenue Trend")
#     monthly = txn.groupby('MonthName').agg(
#         Revenue   = ('TotalAmount', 'sum'),
#         Orders    = ('InvoiceNo', 'nunique'),
#         Customers = ('CustomerID', 'nunique')
#     ).reset_index()

#     month_order = ['January','February','March','April','May','June',
#                    'July','August','September','October','November','December']
#     monthly['MonthName'] = pd.Categorical(monthly['MonthName'], categories=month_order, ordered=True)
#     monthly = monthly.sort_values('MonthName')

#     col1, col2 = st.columns(2)
#     with col1:
#         fig = px.bar(monthly, x='MonthName', y='Revenue',
#                      title='Revenue by Month',
#                      color='Revenue',
#                      color_continuous_scale='Teal')
#         fig.update_layout(xaxis_tickangle=45)
#         st.plotly_chart(fig, use_container_width=True)
#     with col2:
#         fig2 = px.line(monthly, x='MonthName', y='Customers',
#                        title='Unique Customers by Month',
#                        markers=True,
#                        color_discrete_sequence=['#3498db'])
#         fig2.update_layout(xaxis_tickangle=45)
#         st.plotly_chart(fig2, use_container_width=True)

#     st.markdown("---")

#     # Quarterly Revenue
#     st.subheader("📊 Quarterly Revenue")
#     quarterly = txn.groupby('Quarter')['TotalAmount'].sum().reset_index()
#     quarterly.columns = ['Quarter', 'Revenue']
#     fig3 = px.bar(quarterly, x='Quarter', y='Revenue',
#                   title='Revenue by Quarter',
#                   color='Quarter',
#                   color_discrete_sequence=px.colors.qualitative.Set2,
#                   text='Revenue')
#     fig3.update_traces(texttemplate='£%{text:,.0f}', textposition='outside')
#     fig3.update_layout(showlegend=False)
#     st.plotly_chart(fig3, use_container_width=True)

#     st.markdown("---")

#     # Peak Hours and Days
#     col1, col2 = st.columns(2)
#     with col1:
#         st.subheader("🕐 Revenue by Hour")
#         hourly = txn.groupby('Hour')['TotalAmount'].sum().reset_index()
#         fig4 = px.bar(hourly, x='Hour', y='TotalAmount',
#                       title='Peak Hours',
#                       color='TotalAmount',
#                       color_continuous_scale='Blues')
#         st.plotly_chart(fig4, use_container_width=True)

#     with col2:
#         st.subheader("📆 Revenue by Day")
#         day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
#         daily = txn.groupby('DayOfWeek')['TotalAmount'].sum().reset_index()
#         daily['DayOfWeek'] = pd.Categorical(daily['DayOfWeek'], categories=day_order, ordered=True)
#         daily = daily.sort_values('DayOfWeek')
#         fig5 = px.bar(daily, x='DayOfWeek', y='TotalAmount',
#                       title='Peak Days',
#                       color='TotalAmount',
#                       color_continuous_scale='Oranges')
#         st.plotly_chart(fig5, use_container_width=True)

#     st.markdown("---")

#     # Key insights
#     st.subheader("💡 Key Insights")
#     peak_month  = monthly.loc[monthly['Revenue'].idxmax(), 'MonthName']
#     weak_month  = monthly.loc[monthly['Revenue'].idxmin(), 'MonthName']
#     peak_hour   = hourly.loc[hourly['TotalAmount'].idxmax(), 'Hour']
#     peak_day    = daily.loc[daily['TotalAmount'].idxmax(), 'DayOfWeek']
#     peak_quarter= quarterly.loc[quarterly['Revenue'].idxmax(), 'Quarter']

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         st.success(f"📅 Peak Month: **{peak_month}**")
#         st.error(f"📉 Weakest Month: **{weak_month}**")
#     with col2:
#         st.success(f"🕐 Peak Hour: **{int(peak_hour)}:00**")
#         st.success(f"📆 Peak Day: **{peak_day}**")
#     with col3:
#         st.success(f"📊 Peak Quarter: **{peak_quarter}**")
#         st.info("🎯 Best campaign window: **Sep–Nov, Thursday 12PM**")


# # ── SEASONAL ANALYSIS PAGE ──
# elif page == "🌍 Seasonal Analysis":
#     st.header("🌍 Seasonal Analysis")
#     st.markdown("Understand why certain months spike and which products drive it")
#     st.markdown("---")

#     # Season selector
#     seasons = ['🍂 Autumn', '☀️ Summer', '🌸 Spring', '❄️ Winter']
#     selected_season = st.selectbox("Select Season", seasons)

#     season_txn = txn[txn['Season'] == selected_season]

#     # Season metrics
#     col1, col2, col3, col4 = st.columns(4)
#     with col1:
#         st.metric("Total Revenue",
#                   f"£{season_txn['TotalAmount'].sum():,.0f}")
#     with col2:
#         st.metric("Total Orders",
#                   f"{season_txn['InvoiceNo'].nunique():,}")
#     with col3:
#         st.metric("Unique Customers",
#                   f"{season_txn['CustomerID'].nunique():,}")
#     with col4:
#         st.metric("Avg Order Value",
#                   f"£{season_txn.groupby('InvoiceNo')['TotalAmount'].sum().mean():,.0f}")

#     st.markdown("---")

#     col1, col2 = st.columns(2)

#     # Top months in this season
#     with col1:
#         st.subheader("📅 Revenue by Month in Season")
#         month_rev = season_txn.groupby('MonthName')['TotalAmount'].sum().reset_index()
#         month_rev.columns = ['Month', 'Revenue']
#         fig = px.bar(month_rev.sort_values('Revenue', ascending=False),
#                      x='Month', y='Revenue',
#                      title=f'Monthly Revenue — {selected_season}',
#                      color='Revenue',
#                      color_continuous_scale='Teal')
#         st.plotly_chart(fig, use_container_width=True)

#     # Top countries in this season
#     with col2:
#         st.subheader("🌍 Top Countries in Season")
#         country_rev = season_txn.groupby('Country')['TotalAmount'].sum().reset_index()
#         country_rev.columns = ['Country', 'Revenue']
#         country_rev = country_rev.sort_values('Revenue', ascending=False).head(10)
#         fig2 = px.bar(country_rev, x='Revenue', y='Country',
#                       orientation='h',
#                       title=f'Top 10 Countries — {selected_season}',
#                       color='Revenue',
#                       color_continuous_scale='Blues')
#         fig2.update_layout(yaxis={'categoryorder': 'total ascending'})
#         st.plotly_chart(fig2, use_container_width=True)

#     st.markdown("---")

#     # Top products in this season
#     st.subheader(f"🛒 Top Products in {selected_season}")
#     top_products = season_txn.groupby('Description').agg(
#         Total_Revenue  = ('TotalAmount', 'sum'),
#         Total_Quantity = ('Quantity', 'sum'),
#         Times_Ordered  = ('InvoiceNo', 'nunique'),
#         Unique_Customers = ('CustomerID', 'nunique')
#     ).reset_index().sort_values('Total_Revenue', ascending=False).head(15)

#     col1, col2 = st.columns(2)
#     with col1:
#         st.dataframe(top_products, use_container_width=True)
#     with col2:
#         fig3 = px.bar(top_products.head(10),
#                       x='Total_Revenue', y='Description',
#                       orientation='h',
#                       title=f'Top 10 Products by Revenue — {selected_season}',
#                       color='Total_Revenue',
#                       color_continuous_scale='Oranges')
#         fig3.update_layout(yaxis={'categoryorder': 'total ascending'})
#         st.plotly_chart(fig3, use_container_width=True)

#     st.markdown("---")

#     # Why this product sells — drill down
#     st.subheader("🔍 Why Does This Product Sell?")
#     product_list = top_products['Description'].tolist()
#     selected_product = st.selectbox("Select a Product to Analyse", product_list)

#     product_txn = season_txn[season_txn['Description'] == selected_product]

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         st.metric("Total Revenue",   f"£{product_txn['TotalAmount'].sum():,.0f}")
#     with col2:
#         st.metric("Total Qty Sold",  f"{product_txn['Quantity'].sum():,}")
#     with col3:
#         st.metric("Unique Customers",f"{product_txn['CustomerID'].nunique():,}")

#     col1, col2 = st.columns(2)

#     # Which segments buy this product
#     with col1:
#         st.subheader("👥 Which Segments Buy This?")
#         product_customers = product_txn['CustomerID'].unique()
#         seg_breakdown = rfm[rfm['CustomerID'].isin(product_customers)]['Segment'].value_counts().reset_index()
#         seg_breakdown.columns = ['Segment', 'Count']
#         fig4 = px.pie(seg_breakdown, names='Segment', values='Count',
#                       title=f'Segment Breakdown — {selected_product[:30]}',
#                       color_discrete_sequence=px.colors.qualitative.Set2)
#         st.plotly_chart(fig4, use_container_width=True)

#     # Which month in the season sells this product most
#     with col2:
#         st.subheader("📅 Which Month Sells It Most?")
#         prod_monthly = product_txn.groupby('MonthName')['Quantity'].sum().reset_index()
#         fig5 = px.bar(prod_monthly, x='MonthName', y='Quantity',
#                       title=f'Monthly Sales — {selected_product[:30]}',
#                       color='Quantity',
#                       color_continuous_scale='Purples')
#         st.plotly_chart(fig5, use_container_width=True)

#     # Why November specifically is high
#     if selected_season == '🍂 Autumn':
#         st.markdown("---")
#         st.subheader("🔥 Why is November the Peak Month?")
#         nov_txn = txn[txn['MonthName'] == 'November']
#         oct_txn = txn[txn['MonthName'] == 'October']

#         col1, col2, col3 = st.columns(3)
#         with col1:
#             st.metric("November Revenue",
#                       f"£{nov_txn['TotalAmount'].sum():,.0f}",
#                       f"+£{nov_txn['TotalAmount'].sum() - oct_txn['TotalAmount'].sum():,.0f} vs Oct")
#         with col2:
#             st.metric("November Orders",
#                       f"{nov_txn['InvoiceNo'].nunique():,}",
#                       f"+{nov_txn['InvoiceNo'].nunique() - oct_txn['InvoiceNo'].nunique():,} vs Oct")
#         with col3:
#             st.metric("November Customers",
#                       f"{nov_txn['CustomerID'].nunique():,}",
#                       f"+{nov_txn['CustomerID'].nunique() - oct_txn['CustomerID'].nunique():,} vs Oct")

#         st.info("📦 **Reason:** November spike is driven by Black Friday, early Christmas wholesale orders and Q4 bulk buying from B2B customers")

#         # Top products that drove November
#         nov_top = nov_txn.groupby('Description')['TotalAmount'].sum().reset_index()
#         nov_top.columns = ['Product', 'Revenue']
#         nov_top = nov_top.sort_values('Revenue', ascending=False).head(10)
#         st.subheader("🏆 Top Products That Drove November Sales")
#         st.dataframe(nov_top, use_container_width=True)
   



import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import timedelta
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="RFM Customer Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 RFM Customer Analytics Dashboard")

# Auto load files directly from path
RFM_PATH = '/home/nilesh/python/rfm_segmentation_results.csv'
TXN_PATH = '/home/nilesh/python/transactions_cleaned.csv'

@st.cache_data
def load_data():
    rfm = pd.read_csv(RFM_PATH)
    txn = pd.read_csv(TXN_PATH)
    txn['InvoiceDate'] = pd.to_datetime(txn['InvoiceDate'])
    return rfm, txn

try:
    rfm, txn = load_data()
    st.success(f"RFM loaded: {rfm.shape[0]} customers | Transactions loaded: {txn.shape[0]} rows")
except Exception as e:
    st.error(f"Error loading files: {e}")
    st.stop()

# ── FESTIVAL / PURPOSE MAPPING ──
# Maps each month to its likely purchase drivers and marketing ideas
MONTH_FESTIVAL_MAP = {
    'January': {
        'festivals': ['New Year Celebrations', 'Winter Sales'],
        'purpose': 'Post-holiday clearance shopping, New Year home refresh, gifting leftovers',
        'buyer_intent': 'Value seekers, bargain hunters after holiday splurge',
        'marketing_ideas': [
            '🎉 "New Year, New Home" promotions on home décor',
            '💰 January clearance bundles — discount slow-moving stock',
            '📧 Re-engage lapsed customers with "We miss you" deal',
            '🏷️ Flash sales on giftware & stationery for back-to-office season'
        ],
        'color': '#3498db'
    },
    'February': {
        'festivals': ["Valentine's Day", 'Chinese New Year (some years)'],
        'purpose': 'Romantic gifting, novelty/cute items, cards & decorations',
        'buyer_intent': 'Emotional gifters buying for partners, friends, family',
        'marketing_ideas': [
            '❤️ Curate "Valentine Gift Sets" from your top novelty products',
            '🌹 Bundle heart-themed, red/pink items together',
            '💌 Email campaigns targeting couples & gifters 2 weeks before Feb 14',
            '🎁 "Gift with Purchase" offer to increase average order value'
        ],
        'color': '#e74c3c'
    },
    'March': {
        'festivals': ["Mother's Day (UK)", 'Spring Equinox', 'Easter (some years)'],
        'purpose': 'Mother\'s Day gifting, spring home refresh, Easter decorations',
        'buyer_intent': 'Family-oriented buyers, home decorators welcoming spring',
        'marketing_ideas': [
            '🌸 "Spring Collection" launch — floral, pastel home items',
            '💐 Mother\'s Day gift guides from your top-selling products',
            '🐣 Easter decoration bundles for retail & wholesale buyers',
            '📦 B2B bulk order push — retailers stocking up for spring'
        ],
        'color': '#27ae60'
    },
    'April': {
        'festivals': ['Easter (most years)', 'Spring Shopping'],
        'purpose': 'Easter gifts, spring cleaning supplies, garden & outdoor items',
        'buyer_intent': 'Seasonal refreshers, parents buying for children',
        'marketing_ideas': [
            '🐣 Easter gift hamper bundles',
            '🌿 "Spring Clean" themed product collections',
            '🏡 Home & garden category promotions',
            '📬 Loyalty reward emails to retain post-Q1 buyers'
        ],
        'color': '#f39c12'
    },
    'May': {
        'festivals': ['Bank Holidays (UK)', 'Wedding Season Begins'],
        'purpose': 'Wedding gifts & décor, summer prep, Bank Holiday gifting',
        'buyer_intent': 'Wedding shoppers, event planners, early summer preparers',
        'marketing_ideas': [
            '💍 Wedding gift guide — curate your best gifting products',
            '☀️ Summer preview sale to clear winter stock',
            '🎊 "Event & Party Supplies" category spotlight',
            '📣 Early Bird Summer promotions for loyal customers'
        ],
        'color': '#9b59b6'
    },
    'June': {
        'festivals': ["Father's Day", 'Summer Solstice', 'End of School Year'],
        'purpose': 'Father\'s Day gifts, summer décor, end-of-year celebration items',
        'buyer_intent': 'Gift buyers for fathers, summer entertainers, schools & offices',
        'marketing_ideas': [
            '👔 Father\'s Day gift recommendations from novelty & practical categories',
            '☀️ Summer entertaining — outdoor, garden, party product push',
            '🎓 School/office end-of-year gifts & stationery bundles',
            '📱 SMS campaign targeting repeat buyers for Father\'s Day reminder'
        ],
        'color': '#f1c40f'
    },
    'July': {
        'festivals': ['Summer Holidays', 'Mid-Year Sales'],
        'purpose': 'Holiday shopping, travel accessories, summer gifting',
        'buyer_intent': 'Holiday-mode shoppers, leisure buyers, B2B restock after H1',
        'marketing_ideas': [
            '🏖️ Summer holiday accessories & travel items promotion',
            '📦 Mid-year bulk order incentive for wholesale customers',
            '💰 Summer Flash Sale — clear slow-moving SKUs',
            '🔄 Subscription / repeat order nudge for top customers'
        ],
        'color': '#1abc9c'
    },
    'August': {
        'festivals': ['Back to School', 'Summer Bank Holiday'],
        'purpose': 'Back-to-school supplies, stationery, children\'s items',
        'buyer_intent': 'Parents, teachers, schools stocking up for new academic year',
        'marketing_ideas': [
            '✏️ "Back to School" stationery & novelty product bundle',
            '🎒 School supplies cross-sell with your home storage items',
            '📣 Loyalty points double-up campaign for August buyers',
            '🏷️ Bank Holiday weekend sale to capture holiday shoppers'
        ],
        'color': '#e67e22'
    },
    'September': {
        'festivals': ['Autumn Begins', 'Early Christmas Wholesale Orders'],
        'purpose': 'Retailers & wholesalers start stocking Christmas inventory; autumn home refresh',
        'buyer_intent': 'B2B bulk buyers, retailers planning Christmas stock, early personal shoppers',
        'marketing_ideas': [
            '🎄 Launch "Early Christmas Order" B2B campaign — minimum order discounts',
            '🍂 Autumn home décor collection spotlight',
            '📦 Wholesale priority pricing for September bulk orders',
            '📧 Email Champions & Loyal Customers: "Get ahead of Christmas"'
        ],
        'color': '#d35400'
    },
    'October': {
        'festivals': ['Halloween', 'Diwali (some years)', 'Christmas Pre-stock'],
        'purpose': 'Halloween decorations & novelties, Diwali gifts, retailers building Christmas stock',
        'buyer_intent': 'Seasonal decorators, gifters, wholesale buyers in full Christmas prep mode',
        'marketing_ideas': [
            '🎃 Halloween novelty & decoration product bundle',
            '🪔 Diwali gifting hamper recommendations',
            '🎄 "Christmas is coming" wholesale order push with early-bird discount',
            '📊 Retarget At-Risk customers with October seasonal offers'
        ],
        'color': '#e74c3c'
    },
    'November': {
        'festivals': ['Black Friday', 'Cyber Monday', 'Christmas Gifting Rush', 'Diwali (some years)'],
        'purpose': 'Biggest month: Black Friday deals, Christmas gift buying, wholesale final stock-up',
        'buyer_intent': 'Bargain hunters (Black Friday), Christmas gift buyers, B2B final Q4 orders',
        'marketing_ideas': [
            '🖤 Black Friday: tiered discount — 10% on £50+, 20% on £100+, 30% on £200+',
            '🎄 Christmas gift guide email to all segments',
            '📦 "Last chance for Christmas stock" to wholesale/B2B customers',
            '🎯 Target Champions with VIP early access before Black Friday goes public',
            '🔁 Win-back campaign for Lost/At-Risk customers using BF urgency'
        ],
        'color': '#2c3e50'
    },
    'December': {
        'festivals': ['Christmas', 'New Year Eve', 'Hanukkah'],
        'purpose': 'Christmas gifting, festive decorations, last-minute shopping, New Year celebrations',
        'buyer_intent': 'Last-minute gift buyers, festive decorators, celebration shoppers',
        'marketing_ideas': [
            '🎁 "Last-minute Christmas gifts" — highlight fast-dispatch products',
            '🎄 Christmas decoration & gifting bundles',
            '🥂 New Year Eve party supplies spotlight',
            '📧 Post-Christmas re-engagement: "Treat yourself in January" campaign',
            '🏷️ Boxing Day sale preview to retain December buyers into January'
        ],
        'color': '#c0392b'
    }
}

SEASON_MAP = {
    '🍂 Autumn': ['September', 'October', 'November'],
    '❄️ Winter': ['December', 'January', 'February'],
    '🌸 Spring': ['March', 'April', 'May'],
    '☀️ Summer': ['June', 'July', 'August']
}

# ── SIDEBAR NAVIGATION ──
st.sidebar.title("📊 Navigation")
page = st.sidebar.radio("Go to", [
    "🏠 Overview",
    "👤 Customer Profile",
    "📦 Segment Analysis",
    "📅 Time Analysis",
    "🌍 Seasonal Analysis"       # ← FIXED: was missing from the radio list
])

# ══════════════════════════════════════════════════════
# 🏠 OVERVIEW PAGE
# ══════════════════════════════════════════════════════
if page == "🏠 Overview":
    st.header("🏠 Overview")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Customers", f"{len(rfm):,}")
    with col2:
        st.metric("Total Revenue", f"£{rfm['Monetary'].sum():,.0f}")
    with col3:
        champions = len(rfm[rfm['Segment'] == 'Champions'])
        st.metric("Champions", f"{champions:,}", f"{champions/len(rfm)*100:.1f}% of base")
    with col4:
        at_risk = len(rfm[rfm['Segment'] == 'At Risk'])
        st.metric("At Risk", f"{at_risk:,}", f"{at_risk/len(rfm)*100:.1f}% of base", delta_color="inverse")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        seg_count = rfm['Segment'].value_counts().reset_index()
        seg_count.columns = ['Segment', 'Count']
        fig = px.bar(seg_count, x='Segment', y='Count',
                     title='Customers by Segment', color='Segment',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(showlegend=False, xaxis_tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        seg_rev = rfm.groupby('Segment')['Monetary'].sum().reset_index()
        seg_rev.columns = ['Segment', 'Revenue']
        fig2 = px.bar(seg_rev.sort_values('Revenue', ascending=False),
                      x='Segment', y='Revenue', title='Revenue by Segment',
                      color='Segment', color_discrete_sequence=px.colors.qualitative.Set2)
        fig2.update_layout(showlegend=False, xaxis_tickangle=45)
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Segment Summary Table")
    seg_summary = rfm.groupby('Segment').agg(
        Customers     = ('CustomerID', 'count'),
        Avg_Recency   = ('Recency', 'mean'),
        Avg_Frequency = ('Frequency', 'mean'),
        Avg_Monetary  = ('Monetary', 'mean'),
        Total_Revenue = ('Monetary', 'sum')
    ).round(2).reset_index().sort_values('Total_Revenue', ascending=False)
    st.dataframe(seg_summary, use_container_width=True)


# ══════════════════════════════════════════════════════
# 👤 CUSTOMER PROFILE PAGE
# ══════════════════════════════════════════════════════
elif page == "👤 Customer Profile":
    st.header("👤 Customer Profile")

    customer_ids = sorted(rfm['CustomerID'].unique())
    selected_id  = st.selectbox("Select Customer ID", customer_ids)

    customer     = rfm[rfm['CustomerID'] == selected_id].iloc[0]
    customer_txn = txn[txn['CustomerID'] == selected_id].copy()

    segment_colors = {
        'Champions': '🟢', 'Loyal Customers': '🔵',
        'At Risk': '🟠', 'Cant Lose Them': '🟡',
        'New Customers': '🟣', 'Needs Attention': '🟤',
        'Lost': '🔴', 'Potential Loyalists': '⚪'
    }
    seg  = customer['Segment']
    icon = segment_colors.get(seg, '⚪')

    st.markdown(f"## {icon} Customer {int(selected_id)} — {seg}")
    st.markdown("---")

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1: st.metric("Recency",   f"{int(customer['Recency'])} days")
    with col2: st.metric("Frequency", f"{int(customer['Frequency'])} orders")
    with col3: st.metric("Monetary",  f"£{customer['Monetary']:,.2f}")
    with col4: st.metric("RFM Score", customer['RFM_Score'])
    with col5: st.metric("Segment",   seg)

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📅 Peak Buying Month")
        monthly = customer_txn.groupby('MonthName')['TotalAmount'].sum()
        month_order = ['January','February','March','April','May','June',
                       'July','August','September','October','November','December']
        monthly    = monthly.reindex(month_order).dropna()
        peak_month = monthly.idxmax()
        fig = px.bar(monthly.reset_index(), x='MonthName', y='TotalAmount',
                     title=f"Monthly Spend — Peak: {peak_month}",
                     color='TotalAmount', color_continuous_scale='Teal')
        fig.update_layout(xaxis_tickangle=45)
        st.plotly_chart(fig, use_container_width=True)

        # Show WHY this peak month exists
        if peak_month in MONTH_FESTIVAL_MAP:
            info = MONTH_FESTIVAL_MAP[peak_month]
            st.info(f"**🎯 Why {peak_month}?** {info['purpose']}")
            st.caption(f"🎪 Festivals: {', '.join(info['festivals'])}")

    with col2:
        st.subheader("🕐 Purchase Timeline")
        timeline = customer_txn.groupby('InvoiceDate')['TotalAmount'].sum().reset_index()
        fig2 = px.scatter(timeline, x='InvoiceDate', y='TotalAmount',
                          title="Purchase History", size='TotalAmount',
                          color='TotalAmount', color_continuous_scale='Blues')
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🔮 Next Purchase Prediction")
        avg_gap = customer_txn.sort_values('InvoiceDate')['InvoiceDate'].diff().dt.days.mean()
        last_purchase = customer_txn['InvoiceDate'].max()
        if pd.isna(avg_gap):
            avg_gap = customer['Recency']
        predicted_date  = last_purchase + timedelta(days=int(avg_gap))
        peak_months     = ['September', 'October', 'November']
        predicted_month = predicted_date.strftime('%B')
        seasonal_note   = "🔥 Falls in peak season!" if predicted_month in peak_months else "📅 Normal period"

        st.info(f"**Last Purchase:** {last_purchase.strftime('%d %b %Y')}")
        st.info(f"**Avg Gap Between Purchases:** {int(avg_gap)} days")
        st.success(f"**Predicted Next Purchase:** {predicted_date.strftime('%d %b %Y')}")
        st.write(seasonal_note)

        if predicted_month in MONTH_FESTIVAL_MAP:
            info = MONTH_FESTIVAL_MAP[predicted_month]
            st.markdown(f"**🎪 Upcoming events in {predicted_month}:** {', '.join(info['festivals'])}")
            st.markdown("**💡 Marketing Ideas:**")
            for idea in info['marketing_ideas'][:3]:
                st.markdown(f"- {idea}")

    with col2:
        st.subheader("📣 When to Target This Customer")
        peak_hour = customer_txn.groupby('Hour')['TotalAmount'].sum().idxmax()
        peak_day  = customer_txn.groupby('DayOfWeek')['TotalAmount'].sum().idxmax()
        peak_mon  = peak_month

        st.success(f"**Best Day:** {peak_day}")
        st.success(f"**Best Hour:** {int(peak_hour)}:00 - {int(peak_hour)+1}:00")
        st.success(f"**Best Month:** {peak_mon}")

        strategies = {
            'Champions':           '🎯 Offer VIP rewards & early product access',
            'Loyal Customers':     '💎 Upsell premium products & loyalty points',
            'At Risk':             '⚠️ Send win-back campaign immediately',
            'Cant Lose Them':      '🚨 Re-engage with personalized discount now',
            'New Customers':       '👋 Send onboarding & second purchase incentive',
            'Needs Attention':     '📧 Send targeted promotion to reactivate',
            'Lost':                '💀 Last attempt win-back email campaign',
            'Potential Loyalists': '📈 Offer frequency incentive to increase orders'
        }
        st.warning(f"**Strategy:** {strategies.get(seg, 'Monitor customer')}")

    st.markdown("---")

    st.subheader("🛒 Products This Customer Bought")
    customer_products = customer_txn.groupby('Description').agg(
        Times_Bought = ('Quantity', 'count'),
        Total_Qty    = ('Quantity', 'sum'),
        Total_Spent  = ('TotalAmount', 'sum')
    ).reset_index().sort_values('Total_Spent', ascending=False)
    st.dataframe(customer_products, use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Recommended Products for This Customer")
    same_seg_customers = rfm[rfm['Segment'] == seg]['CustomerID'].tolist()
    seg_txn     = txn[txn['CustomerID'].isin(same_seg_customers)]
    seg_products = seg_txn.groupby('Description')['Quantity'].sum().reset_index()
    seg_products.columns = ['Description', 'Total_Qty']
    already_bought = customer_txn['Description'].unique().tolist()
    recommendations = seg_products[
        ~seg_products['Description'].isin(already_bought)
    ].sort_values('Total_Qty', ascending=False).head(10)

    st.markdown(f"Top 10 products popular among **{seg}** customers that **Customer {int(selected_id)}** has never bought:")
    col1, col2 = st.columns(2)
    with col1:
        st.dataframe(recommendations, use_container_width=True)
    with col2:
        fig = px.bar(recommendations, x='Total_Qty', y='Description',
                     orientation='h', title=f'Top Recommended Products for {seg}',
                     color='Total_Qty', color_continuous_scale='Teal')
        fig.update_layout(yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════
# 📦 SEGMENT ANALYSIS PAGE
# ══════════════════════════════════════════════════════
elif page == "📦 Segment Analysis":
    st.header("📦 Segment Analysis")

    selected_seg = st.selectbox("Filter by Segment", ["All"] + sorted(rfm['Segment'].unique().tolist()))
    filtered = rfm[rfm['Segment'] == selected_seg] if selected_seg != "All" else rfm.copy()

    st.markdown(f"Showing **{len(filtered):,}** customers")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1: st.metric("Avg Recency",   f"{filtered['Recency'].mean():.0f} days")
    with col2: st.metric("Avg Frequency", f"{filtered['Frequency'].mean():.1f} orders")
    with col3: st.metric("Avg Monetary",  f"£{filtered['Monetary'].mean():,.0f}")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        fig = px.histogram(filtered, x='RFM_Total', title='RFM Total Score Distribution',
                           color_discrete_sequence=['#2ecc71'], nbins=15)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.box(filtered, x='Segment', y='Monetary',
                      title='Monetary Distribution by Segment', color='Segment',
                      color_discrete_sequence=px.colors.qualitative.Set2)
        fig2.update_layout(showlegend=False, xaxis_tickangle=45)
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("🔥 RFM Heatmap by Segment")
    heatmap_data = rfm.groupby('Segment')[['R_Score','F_Score','M_Score']].mean().round(2)
    fig3 = px.imshow(heatmap_data, text_auto=True, color_continuous_scale='RdYlGn',
                     title='Average RFM Scores by Segment', aspect='auto')
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("📋 Customer List")
    st.dataframe(filtered[['CustomerID','Recency','Frequency','Monetary',
                            'R_Score','F_Score','M_Score','RFM_Score','Segment']],
                 use_container_width=True)

    csv = filtered.to_csv(index=False).encode('utf-8')
    st.download_button(label="⬇️ Download Filtered Segment CSV", data=csv,
                       file_name=f'segment_{selected_seg}.csv', mime='text/csv')


# ══════════════════════════════════════════════════════
# 📅 TIME ANALYSIS PAGE
# ══════════════════════════════════════════════════════
elif page == "📅 Time Analysis":
    st.header("📅 Time Analysis")
    st.markdown("---")

    st.subheader("📈 Monthly Revenue Trend")
    monthly = txn.groupby('MonthName').agg(
        Revenue   = ('TotalAmount', 'sum'),
        Orders    = ('InvoiceNo', 'nunique'),
        Customers = ('CustomerID', 'nunique')
    ).reset_index()

    month_order = ['January','February','March','April','May','June',
                   'July','August','September','October','November','December']
    monthly['MonthName'] = pd.Categorical(monthly['MonthName'], categories=month_order, ordered=True)
    monthly = monthly.sort_values('MonthName')

    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(monthly, x='MonthName', y='Revenue', title='Revenue by Month',
                     color='Revenue', color_continuous_scale='Teal')
        fig.update_layout(xaxis_tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.line(monthly, x='MonthName', y='Customers',
                       title='Unique Customers by Month', markers=True,
                       color_discrete_sequence=['#3498db'])
        fig2.update_layout(xaxis_tickangle=45)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    st.subheader("📊 Quarterly Revenue")
    quarterly = txn.groupby('Quarter')['TotalAmount'].sum().reset_index()
    quarterly.columns = ['Quarter', 'Revenue']
    fig3 = px.bar(quarterly, x='Quarter', y='Revenue', title='Revenue by Quarter',
                  color='Quarter', color_discrete_sequence=px.colors.qualitative.Set2, text='Revenue')
    fig3.update_traces(texttemplate='£%{text:,.0f}', textposition='outside')
    fig3.update_layout(showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🕐 Revenue by Hour")
        hourly = txn.groupby('Hour')['TotalAmount'].sum().reset_index()
        fig4 = px.bar(hourly, x='Hour', y='TotalAmount', title='Peak Hours',
                      color='TotalAmount', color_continuous_scale='Blues')
        st.plotly_chart(fig4, use_container_width=True)
    with col2:
        st.subheader("📆 Revenue by Day")
        day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
        daily = txn.groupby('DayOfWeek')['TotalAmount'].sum().reset_index()
        daily['DayOfWeek'] = pd.Categorical(daily['DayOfWeek'], categories=day_order, ordered=True)
        daily = daily.sort_values('DayOfWeek')
        fig5 = px.bar(daily, x='DayOfWeek', y='TotalAmount', title='Peak Days',
                      color='TotalAmount', color_continuous_scale='Oranges')
        st.plotly_chart(fig5, use_container_width=True)

    st.markdown("---")

    st.subheader("💡 Key Insights")
    peak_month   = monthly.loc[monthly['Revenue'].idxmax(), 'MonthName']
    weak_month   = monthly.loc[monthly['Revenue'].idxmin(), 'MonthName']
    peak_hour    = hourly.loc[hourly['TotalAmount'].idxmax(), 'Hour']
    peak_day     = daily.loc[daily['TotalAmount'].idxmax(), 'DayOfWeek']
    peak_quarter = quarterly.loc[quarterly['Revenue'].idxmax(), 'Quarter']

    col1, col2, col3 = st.columns(3)
    with col1:
        st.success(f"📅 Peak Month: **{peak_month}**")
        st.error(f"📉 Weakest Month: **{weak_month}**")
    with col2:
        st.success(f"🕐 Peak Hour: **{int(peak_hour)}:00**")
        st.success(f"📆 Peak Day: **{peak_day}**")
    with col3:
        st.success(f"📊 Peak Quarter: **{peak_quarter}**")
        st.info("🎯 Best campaign window: **Sep–Nov, Thursday 12PM**")

    # Why each month spikes — full calendar table
    st.markdown("---")
    st.subheader("🗓️ Why Each Month Spikes — Festival & Purpose Calendar")
    calendar_rows = []
    for m in month_order:
        rev_row = monthly[monthly['MonthName'] == m]
        rev = rev_row['Revenue'].values[0] if len(rev_row) > 0 else 0
        info = MONTH_FESTIVAL_MAP.get(m, {})
        calendar_rows.append({
            'Month':     m,
            'Revenue':   f"£{rev:,.0f}",
            'Festivals': ', '.join(info.get('festivals', [])),
            'Purchase Purpose': info.get('purpose', ''),
            'Buyer Intent': info.get('buyer_intent', '')
        })
    st.dataframe(pd.DataFrame(calendar_rows), use_container_width=True)


# ══════════════════════════════════════════════════════
# 🌍 SEASONAL ANALYSIS PAGE  ← FULLY FIXED & ENHANCED
# ══════════════════════════════════════════════════════
elif page == "🌍 Seasonal Analysis":
    st.header("🌍 Seasonal Analysis")
    st.markdown("Understand **why** customers buy in each season — products, festivals, and marketing ideas")
    st.markdown("---")

    # ── TAB LAYOUT ──
    tab1, tab2, tab3 = st.tabs(["📊 Season Overview", "📅 Month-by-Month Deep Dive", "🛒 Product Purpose Analysis"])

    # ─────────────────────────────────────────────────
    # TAB 1: Season Overview
    # ─────────────────────────────────────────────────
    with tab1:
        seasons = list(SEASON_MAP.keys())
        selected_season = st.selectbox("Select Season", seasons)
        season_months   = SEASON_MAP[selected_season]
        season_txn      = txn[txn['MonthName'].isin(season_months)]

        col1, col2, col3, col4 = st.columns(4)
        with col1: st.metric("Total Revenue",      f"£{season_txn['TotalAmount'].sum():,.0f}")
        with col2: st.metric("Total Orders",        f"{season_txn['InvoiceNo'].nunique():,}")
        with col3: st.metric("Unique Customers",    f"{season_txn['CustomerID'].nunique():,}")
        with col4:
            avg_ov = season_txn.groupby('InvoiceNo')['TotalAmount'].sum().mean()
            st.metric("Avg Order Value", f"£{avg_ov:,.0f}")

        st.markdown("---")

        # Festivals & purpose for this season
        st.subheader(f"🎪 Key Events in {selected_season}")
        for m in season_months:
            info = MONTH_FESTIVAL_MAP.get(m, {})
            with st.expander(f"📅 {m} — {', '.join(info.get('festivals', []))}"):
                st.markdown(f"**🎯 Purchase Purpose:** {info.get('purpose','')}")
                st.markdown(f"**👥 Buyer Intent:** {info.get('buyer_intent','')}")
                st.markdown("**💡 Marketing Ideas:**")
                for idea in info.get('marketing_ideas', []):
                    st.markdown(f"- {idea}")

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            month_rev = season_txn.groupby('MonthName')['TotalAmount'].sum().reset_index()
            month_rev.columns = ['Month', 'Revenue']
            fig = px.bar(month_rev.sort_values('Revenue', ascending=False),
                         x='Month', y='Revenue',
                         title=f'Revenue by Month — {selected_season}',
                         color='Revenue', color_continuous_scale='Teal')
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            country_rev = season_txn.groupby('Country')['TotalAmount'].sum().reset_index()
            country_rev.columns = ['Country', 'Revenue']
            country_rev = country_rev.sort_values('Revenue', ascending=False).head(10)
            fig2 = px.bar(country_rev, x='Revenue', y='Country', orientation='h',
                          title=f'Top 10 Countries — {selected_season}',
                          color='Revenue', color_continuous_scale='Blues')
            fig2.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")

        st.subheader(f"🛒 Top Products in {selected_season}")
        top_products = season_txn.groupby('Description').agg(
            Total_Revenue    = ('TotalAmount', 'sum'),
            Total_Quantity   = ('Quantity', 'sum'),
            Times_Ordered    = ('InvoiceNo', 'nunique'),
            Unique_Customers = ('CustomerID', 'nunique')
        ).reset_index().sort_values('Total_Revenue', ascending=False).head(15)

        col1, col2 = st.columns(2)
        with col1:
            st.dataframe(top_products, use_container_width=True)
        with col2:
            fig3 = px.bar(top_products.head(10), x='Total_Revenue', y='Description',
                          orientation='h', title=f'Top 10 Products — {selected_season}',
                          color='Total_Revenue', color_continuous_scale='Oranges')
            fig3.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig3, use_container_width=True)

    # ─────────────────────────────────────────────────
    # TAB 2: Month-by-Month Deep Dive
    # ─────────────────────────────────────────────────
    with tab2:
        st.subheader("📅 Select a Month to Analyse")
        month_order = ['January','February','March','April','May','June',
                       'July','August','September','October','November','December']
        selected_month = st.selectbox("Choose Month", month_order, index=10)  # default November

        month_txn  = txn[txn['MonthName'] == selected_month]
        month_info = MONTH_FESTIVAL_MAP.get(selected_month, {})

        # Festival context banner
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    padding: 20px; border-radius: 12px; color: white; margin-bottom: 20px;">
            <h3 style="margin:0">🎪 {selected_month} — {', '.join(month_info.get('festivals', []))}</h3>
            <p style="margin: 8px 0 0 0; opacity: 0.9">{month_info.get('purpose','')}</p>
            <p style="margin: 4px 0 0 0; opacity: 0.8; font-size: 0.9em">👥 {month_info.get('buyer_intent','')}</p>
        </div>
        """, unsafe_allow_html=True)

        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1: st.metric("Revenue",         f"£{month_txn['TotalAmount'].sum():,.0f}")
        with col2: st.metric("Orders",           f"{month_txn['InvoiceNo'].nunique():,}")
        with col3: st.metric("Unique Customers", f"{month_txn['CustomerID'].nunique():,}")
        with col4:
            avg = month_txn.groupby('InvoiceNo')['TotalAmount'].sum().mean()
            st.metric("Avg Order Value", f"£{avg:,.0f}")

        st.markdown("---")

        # Top products this month
        st.subheader(f"🛒 Top Products Purchased in {selected_month}")
        month_products = month_txn.groupby('Description').agg(
            Revenue    = ('TotalAmount', 'sum'),
            Qty_Sold   = ('Quantity', 'sum'),
            Num_Orders = ('InvoiceNo', 'nunique'),
            Customers  = ('CustomerID', 'nunique')
        ).reset_index().sort_values('Revenue', ascending=False).head(20)

        col1, col2 = st.columns(2)
        with col1:
            st.dataframe(month_products, use_container_width=True)
        with col2:
            fig = px.bar(month_products.head(10), x='Revenue', y='Description',
                         orientation='h',
                         title=f'Top 10 Products — {selected_month}',
                         color='Revenue', color_continuous_scale='Purples')
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        # Segment breakdown for this month
        st.subheader(f"👥 Which Customer Segments Bought in {selected_month}?")
        month_customers   = month_txn['CustomerID'].unique()
        seg_breakdown     = rfm[rfm['CustomerID'].isin(month_customers)]['Segment'].value_counts().reset_index()
        seg_breakdown.columns = ['Segment', 'Count']

        col1, col2 = st.columns(2)
        with col1:
            fig2 = px.pie(seg_breakdown, names='Segment', values='Count',
                          title=f'Customer Segments Active in {selected_month}',
                          color_discrete_sequence=px.colors.qualitative.Set2)
            st.plotly_chart(fig2, use_container_width=True)
        with col2:
            st.dataframe(seg_breakdown, use_container_width=True)
            st.markdown("**💡 Marketing Ideas for This Month:**")
            for idea in month_info.get('marketing_ideas', []):
                st.markdown(f"- {idea}")

        # Month vs previous month comparison
        st.markdown("---")
        st.subheader(f"📊 {selected_month} vs Previous Month")
        prev_idx   = month_order.index(selected_month)
        prev_month = month_order[prev_idx - 1] if prev_idx > 0 else month_order[-1]
        prev_txn   = txn[txn['MonthName'] == prev_month]

        col1, col2, col3 = st.columns(3)
        with col1:
            rev_diff = month_txn['TotalAmount'].sum() - prev_txn['TotalAmount'].sum()
            st.metric(f"{selected_month} Revenue", f"£{month_txn['TotalAmount'].sum():,.0f}",
                      f"£{rev_diff:+,.0f} vs {prev_month}")
        with col2:
            ord_diff = month_txn['InvoiceNo'].nunique() - prev_txn['InvoiceNo'].nunique()
            st.metric(f"{selected_month} Orders", f"{month_txn['InvoiceNo'].nunique():,}",
                      f"{ord_diff:+,} vs {prev_month}")
        with col3:
            cust_diff = month_txn['CustomerID'].nunique() - prev_txn['CustomerID'].nunique()
            st.metric(f"{selected_month} Customers", f"{month_txn['CustomerID'].nunique():,}",
                      f"{cust_diff:+,} vs {prev_month}")

    # ─────────────────────────────────────────────────
    # TAB 3: Product Purpose Analysis
    # ─────────────────────────────────────────────────
    with tab3:
        st.subheader("🔍 Why Does a Specific Product Sell?")
        st.markdown("Select any product to see **when**, **who**, and **why** it sells — linked to festivals")

        # Product selector
        all_products = txn.groupby('Description')['TotalAmount'].sum().sort_values(ascending=False).head(100).index.tolist()
        selected_product = st.selectbox("Select Product", all_products)

        product_txn = txn[txn['Description'] == selected_product]

        col1, col2, col3 = st.columns(3)
        with col1: st.metric("Total Revenue",    f"£{product_txn['TotalAmount'].sum():,.0f}")
        with col2: st.metric("Total Qty Sold",   f"{product_txn['Quantity'].sum():,}")
        with col3: st.metric("Unique Customers", f"{product_txn['CustomerID'].nunique():,}")

        st.markdown("---")

        col1, col2 = st.columns(2)

        # Monthly sales of this product
        with col1:
            st.subheader("📅 Monthly Sales of This Product")
            prod_monthly = product_txn.groupby('MonthName')['Quantity'].sum().reset_index()
            prod_monthly['MonthName'] = pd.Categorical(
                prod_monthly['MonthName'], categories=month_order, ordered=True)
            prod_monthly = prod_monthly.sort_values('MonthName')
            peak_prod_month = prod_monthly.loc[prod_monthly['Quantity'].idxmax(), 'MonthName']

            fig = px.bar(prod_monthly, x='MonthName', y='Quantity',
                         title=f'Monthly Sales — Peak: {peak_prod_month}',
                         color='Quantity', color_continuous_scale='Oranges')
            fig.update_layout(xaxis_tickangle=45)
            st.plotly_chart(fig, use_container_width=True)

        # Customer segment breakdown
        with col2:
            st.subheader("👥 Which Segments Buy This?")
            prod_customers = product_txn['CustomerID'].unique()
            seg_breakdown  = rfm[rfm['CustomerID'].isin(prod_customers)]['Segment'].value_counts().reset_index()
            seg_breakdown.columns = ['Segment', 'Count']
            fig2 = px.pie(seg_breakdown, names='Segment', values='Count',
                          title=f'Segment Breakdown',
                          color_discrete_sequence=px.colors.qualitative.Set2)
            st.plotly_chart(fig2, use_container_width=True)

        # Why it sells in its peak month
        st.markdown("---")
        st.subheader(f"🎯 Why Does It Peak in {peak_prod_month}?")
        peak_info = MONTH_FESTIVAL_MAP.get(peak_prod_month, {})

        col1, col2 = st.columns(2)
        with col1:
            st.success(f"**Peak Month:** {peak_prod_month}")
            st.info(f"**🎪 Festivals:** {', '.join(peak_info.get('festivals', ['General shopping']))}")
            st.info(f"**🎯 Purchase Purpose:** {peak_info.get('purpose', 'General retail demand')}")
            st.info(f"**👥 Buyer Intent:** {peak_info.get('buyer_intent', '')}")
        with col2:
            st.markdown("**💡 How to Capitalise on This:**")
            for idea in peak_info.get('marketing_ideas', []):
                st.markdown(f"- {idea}")

        # Country breakdown for this product
        st.markdown("---")
        st.subheader(f"🌍 Where Is This Product Bought?")
        prod_country = product_txn.groupby('Country')['TotalAmount'].sum().reset_index()
        prod_country.columns = ['Country', 'Revenue']
        prod_country = prod_country.sort_values('Revenue', ascending=False).head(10)
        fig3 = px.bar(prod_country, x='Revenue', y='Country', orientation='h',
                      title=f'Top Countries for {selected_product[:40]}',
                      color='Revenue', color_continuous_scale='Teal')
        fig3.update_layout(yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig3, use_container_width=True)