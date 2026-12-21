from pathlib import Path
from backend import travel_graph

# Your compiled LangGraph
# travel_graph = graph.compile(checkpointer=checkpointer)

def generate_agent_graph():
    # Get the graph structure
    graph_visualization = travel_graph.get_graph()

    # Generate Mermaid diagram
    mermaid_code = graph_visualization.draw_mermaid()

    # Save Mermaid source
    Path("agent_graph.mmd").write_text(
        mermaid_code,
        encoding="utf-8"
    )

    # Generate PNG image
    png_data = graph_visualization.draw_mermaid_png()

    # Save PNG image
    Path("agent_graph.png").write_bytes(png_data)

    print("Agent graph generated successfully!")
    print("Mermaid file: agent_graph.mmd")
    print("PNG file: agent_graph.png")


if __name__ == "__main__":
    generate_agent_graph()