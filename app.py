import pandas as pd
import seaborn as sns
import streamlit as st
import matplotlib.pyplot as plt

from src.data_checks import numeric_drift_report

st.title("Data Quality and Drift Monitor")
st.write("Upload a baseline CSV and a new-data CSV to compare their data.")

baseline_file = st.file_uploader(
    "Upload Baseline CSV",
    type = ["csv"],
    key = "baseline",
)

new_file = st.file_uploader(
    "Upload New CSV",
    type = ["csv"],
    key = ["new_data"],
)

threshold_percent = st.number_input(
    "Drift Warning Threshold (%)",
    min_value=0.0,
    value = 20.0,
    step = 1.0,
)


if baseline_file is not None or new_file is not None:
    try:
    
        baseline_data = pd.read_csv(baseline_file)
        new_data = pd.read_csv(new_file)
        
        baseline_numeric = set(
            baseline_data.select_dtypes(include="number").columns
        )
            
        new_numeric = set(
            new_data.select_dtypes(include="number").columns
        )
            
        common_numeric_columns = sorted(baseline_numeric & new_numeric)
            
        if not common_numeric_columns:
            st.error("The CSV files have no commo numeric columns.")
                
        else:
            selected_column = st.selectbox(
            "Choose a numeric column to compare",
            common_numeric_columns,
            )
        if st.button("Compare data"):
            report = numeric_drift_report(
                baseline_data = baseline_data,
                new_data = new_data,
                column = selected_column,
                threshold_percent = threshold_percent,
            )    
            
            st.metric(
                "Baseleine average:",
                f"{report['baseline_average']:.2f}",
            )          
            
            st.metric(
                "New-Data average",
                f"{report['new_average']:.2f}",
            )
            if report['possible_drift']:
                st.warning("Possible Drift detected. Please investigate the change.")
                
            else:
                st.success("No significant drift detected.")
            
            baseline_plot = baseline_data[[selected_column]].copy()
            baseline_plot["dataset"] = "Baseline"
            
            new_plot = new_data[[selected_column]].copy()
            new_plot["dataset"] = "New data"
            
            plot_data = pd.concat(
                [baseline_plot, new_plot],
                ignore_index=True,
            )
            
            fig, ax = plt.subplots()
            sns.histplot(
                data = plot_data,
                x = selected_column,
                hue = "dataset",
                bins = 10,
                element = "step",
                fill = False,
                stat = "density",
                common_norm = False,
                ax = ax,
            )
            
            ax.set_title(f"{selected_column} distribution comparison")
            ax.set_xlabel(selected_column)
            ax.set_ylabel("Density")
            
            st.pyplot(fig)
            plt.close(fig)
            
    except (ValueError, pd.errors.EmptyDataError) as error:
        st.error(f"Error: {error}")    
