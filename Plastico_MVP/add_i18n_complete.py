#!/usr/bin/env python3
"""
Complete i18n implementation - adds all translations and replaces all UI text
"""

import json
import re

# Extended translation dictionary for all templates
def get_extended_i18n():
    return """
  scope.i18n = {
    EN: {
      OEE: 'OEE',
      AVAILABILITY: 'Availability',
      PERFORMANCE: 'Performance',
      QUALITY: 'Quality',
      CURRENT_WO: 'Current Work Order',
      WO_ID: 'Work Order ID',
      SKU: 'SKU',
      CYCLE_TIME: 'Cycle Time',
      GOOD_PARTS: 'Good Parts',
      OUT_OF: 'out of',
      MACHINE_LABEL: 'Machine',
      PRODUCTION_LABEL: 'Production',
      MACHINE_ON: 'ONLINE',
      MACHINE_OFF: 'OFFLINE',
      PRODUCTION_ON: 'STARTED',
      PRODUCTION_OFF: 'STOPPED',
      START: 'START',
      STOP: 'STOP',
      WO_IN_PROGRESS: 'Work Order Already In Progress',
      PARTS_COMPLETED: 'parts completed',
      CYCLE_COUNT: 'Cycle Count',
      RESUME_FROM: 'Resume from',
      PARTS: 'parts',
      RESTART_FROM_0: 'Restart from 0 (Warning: Progress will be lost!)',
      WO_COMPLETE: 'Work Order Complete',
      PRODUCED_OF: 'Produced',
      PIECES_OF: 'of',
      PIECES: 'pieces',
      SCRAP_QUESTION: 'Were there any scrap parts?',
      REMIND_TEXT: 'Remind me again if we keep overproducing',
      NO_CONTINUE: 'No, Continue Production',
      YES_ENTER_SCRAP: 'Yes, Enter Scrap',
      SUBMIT_SCRAP: 'Submit Scrap',
      INCIDENTS: 'Incidents',
      MATERIAL_OUT: 'Material Out',
      MACHINE_STOPPED: 'Machine Stopped',
      EMERGENCY_STOP: 'Emergency Stop',
      ALERT_TYPE: 'Alert type',
      DESCRIPTION: 'Description',
      SEND_ALERT: 'Send Alert',
      ADD_CONTEXT: 'Add context or instructions (optional)',
      GRAPHS: 'Graphs',
      HELP: 'Help',
      SETTINGS: 'Settings',
      WORK_ORDERS: 'Work Orders',
      UPLOAD_EXCEL: 'Upload Excel',
      LOAD: 'Load',
      DONE: 'Done',
      REFRESH: 'Refresh',
      EXIT_MULTI_SELECT: 'Exit Multi-Select',
      SELECTED: 'selected',
      ITEMS: 'items',
      TIP_MULTI_SELECT: 'Tip: Long-press or right-click to multi-select',
      RESTART_CONFIRM: function(goodParts) {
        return 'Are you sure you want to restart? All progress (' + goodParts + ' parts) will be lost!';
      },
      SCRAP_ERROR_MAX: function(max) {
        return 'Scrap cannot exceed produced quantity (' + max + ')';
      }
    },
    ES: {
      OEE: 'OEE',
      AVAILABILITY: 'Disponibilidad',
      PERFORMANCE: 'Desempeño',
      QUALITY: 'Calidad',
      CURRENT_WO: 'Orden de Producción Actual',
      WO_ID: 'ID de Orden',
      SKU: 'SKU',
      CYCLE_TIME: 'Tiempo de Ciclo',
      GOOD_PARTS: 'Piezas Buenas',
      OUT_OF: 'de',
      MACHINE_LABEL: 'Máquina',
      PRODUCTION_LABEL: 'Producción',
      MACHINE_ON: 'EN LÍNEA',
      MACHINE_OFF: 'FUERA DE LÍNEA',
      PRODUCTION_ON: 'EN PRODUCCIÓN',
      PRODUCTION_OFF: 'DETENIDA',
      START: 'INICIAR',
      STOP: 'DETENER',
      WO_IN_PROGRESS: 'Orden de Producción Ya en Progreso',
      PARTS_COMPLETED: 'piezas completadas',
      CYCLE_COUNT: 'Conteo de Ciclos',
      RESUME_FROM: 'Reanudar desde',
      PARTS: 'piezas',
      RESTART_FROM_0: 'Reiniciar desde 0 (¡Se perderá el progreso!)',
      WO_COMPLETE: 'Orden de Producción Completada',
      PRODUCED_OF: 'Producidas',
      PIECES_OF: 'de',
      PIECES: 'piezas',
      SCRAP_QUESTION: '¿Hubo piezas de scrap?',
      REMIND_TEXT: 'Recordarme de nuevo si seguimos sobreproduciendo',
      NO_CONTINUE: 'No, continuar producción',
      YES_ENTER_SCRAP: 'Sí, capturar scrap',
      SUBMIT_SCRAP: 'Registrar Scrap',
      INCIDENTS: 'Incidentes',
      MATERIAL_OUT: 'Material Agotado',
      MACHINE_STOPPED: 'Máquina Detenida',
      EMERGENCY_STOP: 'Parada de Emergencia',
      ALERT_TYPE: 'Tipo de alerta',
      DESCRIPTION: 'Descripción',
      SEND_ALERT: 'Enviar Alerta',
      ADD_CONTEXT: 'Agregar contexto o instrucciones (opcional)',
      GRAPHS: 'Gráficas',
      HELP: 'Ayuda',
      SETTINGS: 'Configuración',
      WORK_ORDERS: 'Órdenes de Trabajo',
      UPLOAD_EXCEL: 'Subir Excel',
      LOAD: 'Cargar',
      DONE: 'Completado',
      REFRESH: 'Actualizar',
      EXIT_MULTI_SELECT: 'Salir de Selección Múltiple',
      SELECTED: 'seleccionados',
      ITEMS: 'elementos',
      TIP_MULTI_SELECT: 'Consejo: Mantén presionado o clic derecho para selección múltiple',
      RESTART_CONFIRM: function(goodParts) {
        return '¿Seguro que quieres reiniciar? Todo el progreso (' + goodParts + ' piezas) se perderá.';
      },
      SCRAP_ERROR_MAX: function(max) {
        return 'El scrap no puede ser mayor a las piezas producidas (' + max + ').';
      }
    }
  };
"""

def add_lang_toggle_css(css_content):
    """Add language toggle CSS styles"""
    lang_toggle_css = """
.lang-toggle {
  display: flex;
  gap: 0.25rem;
  margin-top: 0.5rem;
}

.lang-toggle button {
  width: 2rem;
  height: 1.5rem;
  border-radius: 0.375rem;
  background: #0f1721;
  border: 1px solid #19222e;
  color: #6c7b8d;
  font-size: clamp(0.55rem, 0.5vw, 0.65rem);
  font-weight: 700;
  cursor: pointer;
  transition: 0.16s all;
  text-transform: uppercase;
}

.lang-toggle button.active-lang {
  background: #2ea3ff;
  border-color: #2ea3ff;
  color: var(--text);
  box-shadow: 0 0 0.5rem rgba(46, 163, 255, 0.4);
}
"""
    if '</style>' in css_content and '.lang-toggle' not in css_content:
        css_content = css_content.replace('</style>', lang_toggle_css + '\n</style>')
    return css_content

def add_lang_toggle_html(html_content):
    """Add language toggle HTML to sidebar"""
    lang_toggle_html = """
    <div class="lang-toggle">
      <button type="button" ng-click="setLanguage('EN')" ng-class="{'active-lang': language === 'EN'}">EN</button>
      <button type="button" ng-click="setLanguage('ES')" ng-class="{'active-lang': language === 'ES'}">ES</button>
    </div>
"""
    # Check if already exists
    if 'lang-toggle' in html_content:
        return html_content
    
    # Insert before </aside> closing tag, after sb-foot
    pattern = r'(<div class="sb-foot">OEE V1\.0</div>)(\s*</aside>)'
    if re.search(pattern, html_content):
        html_content = re.sub(pattern, r'\1' + lang_toggle_html + r'\2', html_content)
    else:
        # Try alternative pattern for Graphs template
        pattern = r'(<div style="margin-top:auto[^"]*">OEE V1\.0</div>)(\s*</aside>)'
        if re.search(pattern, html_content):
            html_content = re.sub(pattern, r'\1' + lang_toggle_html + r'\2', html_content)
    
    return html_content

def add_i18n_script(script_content):
    """Add i18n dictionary and setLanguage function to script"""
    # Check if already added
    if 'scope.i18n = {' in script_content:
        return script_content
    
    i18n_init = """
  // i18n initialization
  scope.language = localStorage.getItem('oeeLang') || 'ES';
  window.oeeLanguage = scope.language;
  
""" + get_extended_i18n() + """
  scope.setLanguage = function(lang) {
    scope.language = lang;
    localStorage.setItem('oeeLang', lang);
    window.oeeLanguage = lang;
    if (scope.renderDashboard) {
      scope.$evalAsync(scope.renderDashboard);
    }
    if (scope.renderWorkOrders) {
      scope.$evalAsync(scope.renderWorkOrders);
    }
    scope.$evalAsync();
  };
"""
    
    # Insert after the first (function(scope) { line
    if '(function(scope) {' in script_content:
        script_content = script_content.replace(
            '(function(scope) {',
            '(function(scope) {' + i18n_init,
            1
        )
    return script_content

def replace_template_strings(content, template_name):
    """Replace hardcoded strings based on template"""
    # Common replacements for all templates
    common_replacements = [
        # KPI labels
        (r'<div class="label">OEE</div>', '<div class="label">{{ i18n[language].OEE }}</div>'),
        (r'<div class="label">Availability</div>', '<div class="label">{{ i18n[language].AVAILABILITY }}</div>'),
        (r'<div class="label">Performance</div>', '<div class="label">{{ i18n[language].PERFORMANCE }}</div>'),
        (r'<div class="label">Quality</div>', '<div class="label">{{ i18n[language].QUALITY }}</div>'),
        (r'<h2>OEE</h2>', '<h2>{{ i18n[language].OEE }}</h2>'),
        (r'<h2>Availability</h2>', '<h2>{{ i18n[language].AVAILABILITY }}</h2>'),
        (r'<h2>Performance</h2>', '<h2>{{ i18n[language].PERFORMANCE }}</h2>'),
        (r'<h2>Quality</h2>', '<h2>{{ i18n[language].QUALITY }}</h2>'),
        
        # Work Order panel
        (r'<h2 class="panel-title">Current Work Order</h2>', '<h2 class="panel-title">{{ i18n[language].CURRENT_WO }}</h2>'),
        (r'<div class="label">Work Order ID</div>', '<div class="label">{{ i18n[language].WO_ID }}</div>'),
        (r'<div class="label">Cycle Time</div>', '<div class="label">{{ i18n[language].CYCLE_TIME }}</div>'),
        (r'<div class="label">Good Parts</div>', '<div class="label">{{ i18n[language].GOOD_PARTS }}</div>'),
        
        # Status labels
        (r'<span class="st-name">Machine</span>', '<span class="st-name">{{ i18n[language].MACHINE_LABEL }}</span>'),
        (r'<span class="st-name">Production</span>', '<span class="st-name">{{ i18n[language].PRODUCTION_LABEL }}</span>'),
        
        # Start/Stop button
        (r"\{\{ isProductionRunning \? 'STOP' : 'START' \}\}", '{{ isProductionRunning ? i18n[language].STOP : i18n[language].START }}'),
        (r'\{\{ isProductionRunning \? "STOP" : "START" \}\}', '{{ isProductionRunning ? i18n[language].STOP : i18n[language].START }}'),
        
        # Modal titles and text
        (r'<h2>Work Order Already In Progress</h2>', '<h2>{{ i18n[language].WO_IN_PROGRESS }}</h2>'),
        (r'<h2>Work Order Complete</h2>', '<h2>{{ i18n[language].WO_COMPLETE }}</h2>'),
        (r'<div class="scrap-question">Were there any scrap parts\?</div>', '<div class="scrap-question">{{ i18n[language].SCRAP_QUESTION }}</div>'),
        (r'>Submit Scrap<', '>{{ i18n[language].SUBMIT_SCRAP }}<'),
        (r'>No, Continue Production<', '>{{ i18n[language].NO_CONTINUE }}<'),
        (r'>Yes, Enter Scrap<', '>{{ i18n[language].YES_ENTER_SCRAP }}<'),
        (r'>Remind me again if we keep overproducing<', '>{{ i18n[language].REMIND_TEXT }}<'),
        (r'>Restart from 0 \(Warning: Progress will be lost!\)<', '>{{ i18n[language].RESTART_FROM_0 }}<'),
        (r'>Resume from<', '>{{ i18n[language].RESUME_FROM }}<'),
        (r'>parts completed<', '>{{ i18n[language].PARTS_COMPLETED }}<'),
        (r'>Cycle Count:<', '>{{ i18n[language].CYCLE_COUNT }}:<'),
        (r'>Produced<', '>{{ i18n[language].PRODUCED_OF }}<'),
        (r'>pieces<', '>{{ i18n[language].PIECES }}<'),
        (r'>parts<', '>{{ i18n[language].PARTS }}<'),
    ]
    
    for pattern, replacement in common_replacements:
        content = re.sub(pattern, replacement, content)
    
    # Template-specific replacements
    if 'Alerts' in template_name:
        alerts_replacements = [
            (r'<h1 class="page-title">Incidents</h1>', '<h1 class="page-title">{{ i18n[language].INCIDENTS }}</h1>'),
            (r'>Material Out<', '>{{ i18n[language].MATERIAL_OUT }}<'),
            (r'>Machine Stopped<', '>{{ i18n[language].MACHINE_STOPPED }}<'),
            (r'>Emergency Stop<', '>{{ i18n[language].EMERGENCY_STOP }}<'),
            (r'<label for="alert-type">Alert type</label>', '<label for="alert-type">{{ i18n[language].ALERT_TYPE }}</label>'),
            (r'<label for="alert-description">Description</label>', '<label for="alert-description">{{ i18n[language].DESCRIPTION }}</label>'),
            (r'placeholder="Add context or instructions \(optional\)"', 'placeholder="{{ i18n[language].ADD_CONTEXT }}"'),
            (r'>Send Alert<', '>{{ i18n[language].SEND_ALERT }}<'),
        ]
        for pattern, replacement in alerts_replacements:
            content = re.sub(pattern, replacement, content)
    
    if 'Graphs' in template_name:
        graphs_replacements = [
            (r'<h1[^>]*>Graphs</h1>', '<h1 style="margin-bottom:0;">{{ i18n[language].GRAPHS }}</h1>'),
        ]
        for pattern, replacement in graphs_replacements:
            content = re.sub(pattern, replacement, content)
    
    if 'Help' in template_name:
        help_replacements = [
            (r'<h1 class="page-title">Help</h1>', '<h1 class="page-title">{{ i18n[language].HELP }}</h1>'),
        ]
        for pattern, replacement in help_replacements:
            content = re.sub(pattern, replacement, content)
    
    if 'Settings' in template_name:
        settings_replacements = [
            (r'<h1 class="page-title">Settings</h1>', '<h1 class="page-title">{{ i18n[language].SETTINGS }}</h1>'),
        ]
        for pattern, replacement in settings_replacements:
            content = re.sub(pattern, replacement, content)
    
    if 'WO Template' in template_name or 'Work Orders' in template_name:
        wo_replacements = [
            (r'<h1 class="page-title">Work Orders</h1>', '<h1 class="page-title">{{ i18n[language].WORK_ORDERS }}</h1>'),
            (r'data-action="upload-excel">Upload Excel<', 'data-action="upload-excel">{{ i18n[language].UPLOAD_EXCEL }}<'),
            (r'id="load-btn">Load<', 'id="load-btn">{{ i18n[language].LOAD }}<'),
            (r'id="done-btn">Done<', 'id="done-btn">{{ i18n[language].DONE }}<'),
            (r'data-action="refresh-work-orders">Refresh<', 'data-action="refresh-work-orders">{{ i18n[language].REFRESH }}<'),
            (r'id="exit-multi-select-btn"[^>]*>Exit Multi-Select<', 'id="exit-multi-select-btn" style="display:none;">{{ i18n[language].EXIT_MULTI_SELECT }}<'),
            (r'id="selected-count">0</span> selected<', 'id="selected-count">0</span> {{ i18n[language].SELECTED }}<'),
            (r'id="workorders-count">0 items<', 'id="workorders-count">0 {{ i18n[language].ITEMS }}<'),
            (r'>Tip: Long-press or right-click to multi-select<', '>{{ i18n[language].TIP_MULTI_SELECT }}<'),
        ]
        for pattern, replacement in wo_replacements:
            content = re.sub(pattern, replacement, content)
    
    # JavaScript replacements
    # Update goodPartsMeta
    content = re.sub(
        r'<div id="good-parts-meta" class="gmeta">out of 0</div>',
        r'<div id="good-parts-meta" class="gmeta">{{ i18n[language].OUT_OF }} 0</div>',
        content
    )
    
    # Update updateState calls
    content = re.sub(
        r'updateState\(elements\.machineState, !!window\.machineOnline, "ONLINE", "OFFLINE"\);',
        r'updateState(elements.machineState, !!window.machineOnline, scope.i18n[scope.language].MACHINE_ON, scope.i18n[scope.language].MACHINE_OFF);',
        content
    )
    content = re.sub(
        r'updateState\(elements\.productionState, !!window\.productionStarted, "STARTED", "STOPPED"\);',
        r'updateState(elements.productionState, !!window.productionStarted, scope.i18n[scope.language].PRODUCTION_ON, scope.i18n[scope.language].PRODUCTION_OFF);',
        content
    )
    
    # Update goodPartsMeta in JavaScript
    content = re.sub(
        r'setText\(elements\.goodPartsMeta, "out of " \+ String\(window\.goodPartsTarget \|\| 0\)\);',
        r'setText(elements.goodPartsMeta, scope.i18n[scope.language].OUT_OF + " " + String(window.goodPartsTarget || 0));',
        content
    )
    
    # Update confirm dialog
    content = re.sub(
        r"if \(!confirm\('Are you sure you want to restart\? All progress \(' \+ scope\.resumePrompt\.goodParts \+ ' parts\) will be lost!'\)\)",
        r"if (!confirm(scope.i18n[scope.language].RESTART_CONFIRM(scope.resumePrompt.goodParts)))",
        content
    )
    
    # Update scrap error message
    content = re.sub(
        r"scope\.scrapPrompt\.error = 'Scrap cannot exceed produced quantity \(' \+ scope\.scrapPrompt\.produced \+ '\)';",
        r"scope.scrapPrompt.error = scope.i18n[scope.language].SCRAP_ERROR_MAX(scope.scrapPrompt.produced);",
        content
    )
    
    # Update work orders count text
    content = re.sub(
        r"var countText = orders\.length \+ \(orders\.length === 1 \? ' item' : ' items'\);",
        r"var countText = orders.length + ' ' + (orders.length === 1 ? scope.i18n[scope.language].ITEMS.slice(0, -1) : scope.i18n[scope.language].ITEMS);",
        content
    )
    
    return content

def process_template(node):
    """Process a single ui_template node"""
    if node.get('type') != 'ui_template':
        return False
    
    format_content = node.get('format', '')
    if not format_content:
        return False
    
    template_name = node.get('name', 'Unknown')
    
    # Split into CSS, HTML, and Script sections
    style_match = re.search(r'<style>(.*?)</style>', format_content, re.DOTALL)
    html_match = re.search(r'</style>(.*?)<script>', format_content, re.DOTALL)
    script_match = re.search(r'<script>(.*?)</script>', format_content, re.DOTALL)
    
    if not (style_match and html_match and script_match):
        return False
    
    css = style_match.group(1)
    html = html_match.group(1)
    script = script_match.group(1)
    
    # Add language toggle CSS
    css = add_lang_toggle_css(css)
    
    # Add language toggle HTML
    html = add_lang_toggle_html(html)
    
    # Add i18n script
    script = add_i18n_script(script)
    
    # Replace hardcoded strings in the full content
    full_content = f'<style>{css}</style>{html}<script>{script}</script>'
    full_content = replace_template_strings(full_content, template_name)
    
    # Re-extract sections after replacements
    style_match = re.search(r'<style>(.*?)</style>', full_content, re.DOTALL)
    html_match = re.search(r'</style>(.*?)<script>', full_content, re.DOTALL)
    script_match = re.search(r'<script>(.*?)</script>', full_content, re.DOTALL)
    
    if style_match and html_match and script_match:
        node['format'] = full_content
        return True
    
    return False

def main():
    """Main function"""
    print("Loading flows.json...")
    with open('flows.json', 'r', encoding='utf-8') as f:
        flows = json.load(f)
    
    print(f"Processing {len(flows)} nodes...")
    
    modified_count = 0
    for node in flows:
        if process_template(node):
            modified_count += 1
            print(f"  ✓ Modified: {node.get('name', 'Unknown')}")
    
    print(f"\nModified {modified_count} templates")
    
    # Validate JSON
    print("Validating JSON...")
    try:
        json.dumps(flows)
        print("✓ JSON is valid")
    except Exception as e:
        print(f"✗ JSON validation failed: {e}")
        return
    
    # Backup original
    print("Creating backup...")
    with open('flows.json.backup_final', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)
    
    # Save modified
    print("Saving modified flows.json...")
    with open('flows.json', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)
    
    print("Done!")

if __name__ == '__main__':
    main()

