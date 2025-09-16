import gradio as gr
import requests

def get_country_data(country):
    response = requests.get(f"http://127.0.0.1:8000/country_trendline/{country}")
    return response.json()

def post_trendline(timestamps, data):
    payload = {"timestamps": [int(x) for x in timestamps.split(',')], 
               "data": [float(x) for x in data.split(',')]}
    response = requests.post("http://127.0.0.1:8000/fit_trendline/", json=payload)
    return response.json()

with gr.Blocks() as demo:
    gr.Markdown("# Simple API Frontend")
    
    # GET section
    country_input = gr.Textbox(label="Country Name")
    get_button = gr.Button("Get Country Data")
    get_output = gr.JSON()
    get_button.click(get_country_data, country_input, get_output)
    
    # POST section
    timestamps_input = gr.Textbox(label="Timestamps (comma separated)")
    data_input = gr.Textbox(label="Data (comma separated)")
    post_button = gr.Button("Calculate Trendline")
    post_output = gr.JSON()
    post_button.click(post_trendline, [timestamps_input, data_input], post_output)

demo.launch()