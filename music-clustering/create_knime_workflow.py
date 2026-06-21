"""
Generate KNIME workflow (.knwf) for Spotify Music Clustering.
"""

import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_CSV = BASE_DIR / "dataset" / "SpotifyFeatures.csv"
OUTPUT_FILE = BASE_DIR / "Spotify_Clustering.knwf"

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

# ============================================================
# Node settings XML files (stored as node_N/settings.xml)
# ============================================================

def node1_settings():
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <entry key="file_selection" type="xstring" value="file:///{esc(DATASET_CSV)}"/>
  <entry key="has_row_header" type="xboolean" value="true"/>
  <entry key="has_col_header" type="xboolean" value="true"/>
  <entry key="delimiter" type="xstring" value=","/>
  <entry key="quote_char" type="xstring" value="&quot;"/>
  <entry key="limit_rows" type="xboolean" value="false"/>
</config>"""

def node2_settings():
    return """<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <config key="filter">
    <config key="include_list">
      <entry key="column_names" type="xstring" value="energy,danceability,track_name,artist_name,genre"/>
    </config>
  </config>
</config>"""

def node3_settings():
    return """<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <entry key="method" type="xstring" value="Z-Score"/>
  <entry key="selected_columns" type="xstring" value="energy,danceability"/>
</config>"""

def node4_settings():
    return """<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <entry key="number_of_clusters" type="xint" value="4"/>
  <entry key="max_iterations" type="xint" value="100"/>
  <entry key="random_seed" type="xint" value="42"/>
  <entry key="use_columns" type="xstring" value="energy,danceability"/>
  <entry key="normalize" type="xboolean" value="false"/>
  <entry key="k_means_plus_plus" type="xboolean" value="true"/>
</config>"""

def node5_settings():
    return """<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <entry key="x_column" type="xstring" value="energy"/>
  <entry key="y_column" type="xstring" value="danceability"/>
  <entry key="color_column" type="xstring" value="Cluster"/>
</config>"""

def node6_settings():
    return """<?xml version="1.0" encoding="UTF-8"?>
<config key="settings" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd"/>"""


NODE_FACTORIES = {
    1: "org.knime.base.node.io.filehandling.csv.reader.CSVReaderNodeFactory",
    2: "org.knime.base.node.preprocessing.filter.column.FilterColumnNodeFactory",
    3: "org.knime.base.node.preprocessing.normalize.NormalizerNodeFactory",
    4: "org.knime.base.node.mine.cluster.kmeans.KMeansNodeFactory",
    5: "org.knime.base.node.viz.plotter.scatter.ScatterPlotNodeFactory",
    6: "org.knime.base.node.viz.table.TableNodeFactory",
}

NODE_NAMES = {
    1: "CSV Reader",
    2: "Column Filter",
    3: "Normalizer",
    4: "K-Means",
    5: "Scatter Plot",
    6: "Interactive Table",
}

NODE_POSITIONS = {
    1: (50, 100),
    2: (300, 100),
    3: (550, 100),
    4: (800, 100),
    5: (1100, 100),
    6: (1100, 350),
}

def build_workflow_knime():
    nodes_xml = ""
    for nid in range(1, 7):
        fx = NODE_FACTORIES[nid]
        nm = NODE_NAMES[nid]
        x, y = NODE_POSITIONS[nid]
        nodes_xml += f"""    <config key="node_{nid}">
      <entry key="id" type="xint" value="{nid}"/>
      <entry key="factory" type="xstring" value="{fx}"/>
      <entry key="name" type="xstring" value="{nm}"/>
      <entry key="x" type="xint" value="{x}"/>
      <entry key="y" type="xint" value="{y}"/>
      <entry key="level" type="xint" value="0"/>
      <entry key="node_settings_file" type="xstring" value="node_{nid}/settings.xml"/>
    </config>
"""

    connections_xml = """    <config key="connection_1_2">
      <entry key="sourceID" type="xint" value="1"/>
      <entry key="targetID" type="xint" value="2"/>
      <entry key="sourcePort" type="xint" value="0"/>
      <entry key="targetPort" type="xint" value="0"/>
    </config>
    <config key="connection_2_3">
      <entry key="sourceID" type="xint" value="2"/>
      <entry key="targetID" type="xint" value="3"/>
      <entry key="sourcePort" type="xint" value="0"/>
      <entry key="targetPort" type="xint" value="0"/>
    </config>
    <config key="connection_3_4">
      <entry key="sourceID" type="xint" value="3"/>
      <entry key="targetID" type="xint" value="4"/>
      <entry key="sourcePort" type="xint" value="0"/>
      <entry key="targetPort" type="xint" value="0"/>
    </config>
    <config key="connection_4_5">
      <entry key="sourceID" type="xint" value="4"/>
      <entry key="targetID" type="xint" value="5"/>
      <entry key="sourcePort" type="xint" value="0"/>
      <entry key="targetPort" type="xint" value="0"/>
    </config>
    <config key="connection_4_6">
      <entry key="sourceID" type="xint" value="4"/>
      <entry key="targetID" type="xint" value="6"/>
      <entry key="sourcePort" type="xint" value="0"/>
      <entry key="targetPort" type="xint" value="1"/>
    </config>"""

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<config key="workflow" xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/2008/09/XMLConfig.xsd">
  <entry key="name" type="xstring" value="Spotify_Clustering"/>
  <config key="nodes">
{nodes_xml}  </config>
  <config key="connections">
{connections_xml}
  </config>
</config>"""


def create_knwf():
    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    settings_funcs = {
        1: node1_settings,
        2: node2_settings,
        3: node3_settings,
        4: node4_settings,
        5: node5_settings,
        6: node6_settings,
    }

    with zipfile.ZipFile(OUTPUT_FILE, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("workflow.knime", build_workflow_knime())
        for nid, func in settings_funcs.items():
            zf.writestr(f"node_{nid}/settings.xml", func())

    print(f"KNIME workflow created: {OUTPUT_FILE}")
    print(f"File size: {OUTPUT_FILE.stat().st_size} bytes")
    print("Contents:")
    with zipfile.ZipFile(OUTPUT_FILE, "r") as zf:
        for info in zf.infolist():
            print(f"  {info.filename} ({info.file_size} bytes)")


if __name__ == "__main__":
    create_knwf()
