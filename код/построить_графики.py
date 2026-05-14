import xml.etree.ElementTree as ET
import os
import math

os.makedirs('визуализации', exist_ok=True)

# ============================================
# GRAPH 1: Term Frequency Bar Chart (SVG)
# ============================================

# Data from Table 5
terms = ['Deepfake', 'AIGC', 'Синтетический\nконтент', 'Генеративный\nконтент', 'Фейк ньюс', 'Синтетические\nмедиа']
english = [50, 39, 7, 3, 1, 0]
russian = [14, 7, 39, 8, 32, 0]
chinese = [8, 51, 2, 39, 0, 0]

# SVG parameters
width, height = 900, 600
margin_left, margin_right = 100, 40
margin_top, margin_bottom = 80, 80
chart_width = width - margin_left - margin_right
chart_height = height - margin_top - margin_bottom

svg = ET.Element('svg', {
    'xmlns': 'http://www.w3.org/2000/svg',
    'width': str(width),
    'height': str(height),
    'viewBox': f'0 0 {width} {height}'
})

# Background
ET.SubElement(svg, 'rect', {'width': '100%', 'height': '100%', 'fill': 'white'})

# Title
title = ET.SubElement(svg, 'text', {
    'x': str(width/2), 'y': '35',
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '18',
    'font-weight': 'bold',
    'fill': '#2c3e50'
})
title.text = 'Частотность ключевых терминов в трёх научных дискурсах'

title2 = ET.SubElement(svg, 'text', {
    'x': str(width/2), 'y': '55',
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '13',
    'fill': '#7f8c8d'
})
title2.text = 'Frequency of Key Terms Across Three Academic Discourses'

# Y-axis
ET.SubElement(svg, 'line', {
    'x1': str(margin_left), 'y1': str(margin_top),
    'x2': str(margin_left), 'y2': str(height - margin_bottom),
    'stroke': '#34495e', 'stroke-width': '2'
})

# X-axis
ET.SubElement(svg, 'line', {
    'x1': str(margin_left), 'y1': str(height - margin_bottom),
    'x2': str(width - margin_right), 'y2': str(height - margin_bottom),
    'stroke': '#34495e', 'stroke-width': '2'
})

# Y-axis labels and grid
for i in range(0, 61, 10):
    y = height - margin_bottom - (i / 60) * chart_height
    if i > 0:
        ET.SubElement(svg, 'line', {
            'x1': str(margin_left), 'y1': str(y),
            'x2': str(width - margin_right), 'y2': str(y),
            'stroke': '#ecf0f1', 'stroke-width': '1'
        })
    label = ET.SubElement(svg, 'text', {
        'x': str(margin_left - 10), 'y': str(y + 4),
        'text-anchor': 'end',
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '11',
        'fill': '#7f8c8d'
    })
    label.text = f'{i}%'

# Y-axis title
ylabel = ET.SubElement(svg, 'text', {
    'x': '25', 'y': str(height/2),
    'text-anchor': 'middle',
    'transform': f'rotate(-90, 25, {height/2})',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '12',
    'font-weight': 'bold',
    'fill': '#2c3e50'
})
ylabel.text = 'Доля в выборке (%)'

# Bars
n_terms = len(terms)
bar_group_width = chart_width / n_terms
bar_width = bar_group_width * 0.25
colors = ['#4A90D9', '#E74C3C', '#2ECC71']
labels = ['Английский', 'Русский', 'Китайский']

for i, term in enumerate(terms):
    group_x = margin_left + i * bar_group_width + bar_group_width * 0.1
    values = [english[i], russian[i], chinese[i]]
    
    for j, (val, color, label) in enumerate(zip(values, colors, labels)):
        bar_h = (val / 60) * chart_height
        bar_x = group_x + j * bar_width
        bar_y = height - margin_bottom - bar_h
        
        ET.SubElement(svg, 'rect', {
            'x': str(bar_x), 'y': str(bar_y),
            'width': str(bar_width - 2), 'height': str(bar_h),
            'fill': color, 'stroke': 'black', 'stroke-width': '0.5',
            'opacity': '0.85'
        })
        
        if val > 0:
            val_label = ET.SubElement(svg, 'text', {
                'x': str(bar_x + (bar_width - 2)/2), 'y': str(bar_y - 3),
                'text-anchor': 'middle',
                'font-family': 'DejaVu Sans, Arial, sans-serif',
                'font-size': '9',
                'font-weight': 'bold',
                'fill': '#2c3e50'
            })
            val_label.text = f'{val}%'
    
    term_label = ET.SubElement(svg, 'text', {
        'x': str(group_x + bar_group_width * 0.35), 'y': str(height - margin_bottom + 20),
        'text-anchor': 'middle',
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '10',
        'fill': '#2c3e50'
    })
    term_label.text = term

# Legend
legend_x = width - margin_right - 150
for j, (color, label) in enumerate(zip(colors, labels)):
    ET.SubElement(svg, 'rect', {
        'x': str(legend_x), 'y': str(margin_top + j * 22),
        'width': '15', 'height': '15', 'fill': color, 'stroke': 'black', 'stroke-width': '0.5'
    })
    leg_label = ET.SubElement(svg, 'text', {
        'x': str(legend_x + 22), 'y': str(margin_top + j * 22 + 12),
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '11',
        'fill': '#2c3e50'
    })
    leg_label.text = label

# Source
source = ET.SubElement(svg, 'text', {
    'x': str(width/2), 'y': str(height - 15),
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '9',
    'fill': '#95a5a6',
    'font-style': 'italic'
})
source.text = 'Источник: Google Scholar, РИНЦ, CNKI (2018–2025)'

# Save
ET.ElementTree(svg).write('визуализации/график_частотности_терминов.svg', encoding='utf-8', xml_declaration=True)
print('✓ График 1: частотность терминов (SVG) — сохранён')

# ============================================
# GRAPH 2: Radar Chart — Media-Systemic Embeddedness (SVG)
# ============================================

width2, height2 = 700, 700
cx, cy = width2 // 2, height2 // 2
radius = 250

svg2 = ET.Element('svg', {
    'xmlns': 'http://www.w3.org/2000/svg',
    'width': str(width2),
    'height': str(height2),
    'viewBox': f'0 0 {width2} {height2}'
})

ET.SubElement(svg2, 'rect', {'width': '100%', 'height': '100%', 'fill': 'white'})

# Title
title_r = ET.SubElement(svg2, 'text', {
    'x': str(width2/2), 'y': '30',
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '18',
    'font-weight': 'bold',
    'fill': '#2c3e50'
})
title_r.text = 'Медиасистемная включённость научных дискурсов'

title_r2 = ET.SubElement(svg2, 'text', {
    'x': str(width2/2), 'y': '50',
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '13',
    'fill': '#7f8c8d'
})
title_r2.text = 'Media-Systemic Embeddedness of Academic Discourses'

# Categories
categories = ['Публичная\nдистрибуция', 'Функциональность', 'Аудиторная\nвключённость', 'Общественный\nэффект']
n_cat = len(categories)
angles = [i * 2 * math.pi / n_cat - math.pi/2 for i in range(n_cat)]

# Grid circles and labels
for scale in range(2, 11, 2):
    r = (scale / 10) * radius
    ET.SubElement(svg2, 'circle', {
        'cx': str(cx), 'cy': str(cy), 'r': str(r),
        'fill': 'none', 'stroke': '#ecf0f1', 'stroke-width': '1'
    })
    label = ET.SubElement(svg2, 'text', {
        'x': str(cx + 5), 'y': str(cy - r + 4),
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '9',
        'fill': '#95a5a6'
    })
    label.text = str(scale)

# Axis lines and labels
for i, (angle, cat) in enumerate(zip(angles, categories)):
    x_end = cx + radius * 1.15 * math.cos(angle)
    y_end = cy + radius * 1.15 * math.sin(angle)
    x_line = cx + radius * math.cos(angle)
    y_line = cy + radius * math.sin(angle)
    
    ET.SubElement(svg2, 'line', {
        'x1': str(cx), 'y1': str(cy),
        'x2': str(x_line), 'y2': str(y_line),
        'stroke': '#bdc3c7', 'stroke-width': '1.5'
    })
    
    cat_label = ET.SubElement(svg2, 'text', {
        'x': str(x_end), 'y': str(y_end),
        'text-anchor': 'middle',
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '11',
        'font-weight': 'bold',
        'fill': '#2c3e50'
    })
    cat_label.text = cat

# Data
data_sets = {
    'Английский': ([5.2, 8.2, 3.9, 7.2], '#4A90D9'),
    'Русский': ([4.8, 6.5, 7.1, 7.8], '#E74C3C'),
    'Китайский': ([6.1, 7.4, 5.2, 6.3], '#2ECC71')
}

for label, (values, color) in data_sets.items():
    points = []
    for val, angle in zip(values, angles):
        r = (val / 10) * radius
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        points.append(f'{x:.1f},{y:.1f}')
    
    ET.SubElement(svg2, 'polygon', {
        'points': ' '.join(points),
        'fill': color, 'opacity': '0.15',
        'stroke': 'none'
    })
    
    ET.SubElement(svg2, 'polygon', {
        'points': ' '.join(points),
        'fill': 'none', 'stroke': color,
        'stroke-width': '3'
    })
    
    for val, angle in zip(values, angles):
        r = (val / 10) * radius
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        ET.SubElement(svg2, 'circle', {
            'cx': str(x), 'cy': str(y), 'r': '6',
            'fill': color, 'stroke': 'white', 'stroke-width': '2'
        })

# Legend
legend_x = width2 - 140
legend_y = height2 - 100
for j, (label, (_, color)) in enumerate(data_sets.items()):
    ET.SubElement(svg2, 'circle', {
        'cx': str(legend_x), 'cy': str(legend_y + j * 25), 'r': '8',
        'fill': color, 'stroke': 'white', 'stroke-width': '2'
    })
    leg_label = ET.SubElement(svg2, 'text', {
        'x': str(legend_x + 18), 'y': str(legend_y + j * 25 + 5),
        'font-family': 'DejaVu Sans, Arial, sans-serif',
        'font-size': '12',
        'font-weight': 'bold',
        'fill': '#2c3e50'
    })
    leg_label.text = label

# Scale note
scale_note = ET.SubElement(svg2, 'text', {
    'x': str(width2/2), 'y': str(height2 - 20),
    'text-anchor': 'middle',
    'font-family': 'DejaVu Sans, Arial, sans-serif',
    'font-size': '9',
    'fill': '#95a5a6',
    'font-style': 'italic'
})
scale_note.text = 'Шкала: 0–10 | Scale: 0–10 | Авторский анализ 720 публикаций'

# Save
ET.ElementTree(svg2).write('визуализации/график_медиасистемной_включенности.svg', encoding='utf-8', xml_declaration=True)
print('✓ График 2: медиасистемная включённость (SVG) — сохранён')
print('')
print('Все визуализации созданы в папке визуализации/')
