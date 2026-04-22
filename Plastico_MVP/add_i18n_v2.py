#!/usr/bin/env python3
"""
Comprehensive script to add bilingual (EN/ES) support to Node-RED flows.json
This version properly replaces all hardcoded UI text with i18n bindings
"""

import json
import re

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
    # Insert before closing </style>
    if '</style>' in css_content:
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
    # Insert before </aside> closing tag, after sb-foot
    pattern = r'(<div class="sb-foot">OEE V1\.0</div>)(\s*</aside>)'
    replacement = r'\1' + lang_toggle_html + r'\2'
    html_content = re.sub(pattern, replacement, html_content)
    return html_content

def add_i18n_script(script_content):
    """Add i18n dictionary and setLanguage function to script"""
    i18n_init = """
  // i18n initialization
  scope.language = localStorage.getItem('oeeLang') || 'ES';
  window.oeeLanguage = scope.language;
  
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
      RESTART_CONFIRM: function(goodParts) {
        return '¿Seguro que quieres reiniciar? Todo el progreso (' + goodParts + ' piezas) se perderá.';
      },
      SCRAP_ERROR_MAX: function(max) {
        return 'El scrap no puede ser mayor a las piezas producidas (' + max + ').';
      }
    }
  };
  
  scope.setLanguage = function(lang) {
    scope.language = lang;
    localStorage.setItem('oeeLang', lang);
    window.oeeLanguage = lang;
    if (scope.renderDashboard) {
      scope.$evalAsync(scope.renderDashboard);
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

def replace_hardcoded_strings(content):
    """Replace hardcoded English strings with i18n bindings"""
    # HTML replacements - be very specific with patterns
    replacements = [
        # KPI labels in divs
        (r'<div class="label">OEE</div>', '<div class="label">{{ i18n[language].OEE }}</div>'),
        (r'<div class="label">Availability</div>', '<div class="label">{{ i18n[language].AVAILABILITY }}</div>'),
        (r'<div class="label">Performance</div>', '<div class="label">{{ i18n[language].PERFORMANCE }}</div>'),
        (r'<div class="label">Quality</div>', '<div class="label">{{ i18n[language].QUALITY }}</div>'),
        
        # Work Order panel title
        (r'<h2 class="panel-title">Current Work Order</h2>', '<h2 class="panel-title">{{ i18n[language].CURRENT_WO }}</h2>'),
        
        # Work Order fields
        (r'<div class="label">Work Order ID</div>', '<div class="label">{{ i18n[language].WO_ID }}</div>'),
        (r'<div class="label">Cycle Time</div>', '<div class="label">{{ i18n[language].CYCLE_TIME }}</div>'),
        (r'<div class="label">Good Parts</div>', '<div class="label">{{ i18n[language].GOOD_PARTS }}</div>'),
        
        # Status labels
        (r'<span class="st-name">Machine</span>', '<span class="st-name">{{ i18n[language].MACHINE_LABEL }}</span>'),
        (r'<span class="st-name">Production</span>', '<span class="st-name">{{ i18n[language].PRODUCTION_LABEL }}</span>'),
        
        # Start/Stop button - handle both single and double quotes
        (r"\{\{ isProductionRunning \? 'STOP' : 'START' \}\}", '{{ isProductionRunning ? i18n[language].STOP : i18n[language].START }}'),
        (r'\{\{ isProductionRunning \? "STOP" : "START" \}\}', '{{ isProductionRunning ? i18n[language].STOP : i18n[language].START }}'),
        
        # Modal titles
        (r'<h2>Work Order Already In Progress</h2>', '<h2>{{ i18n[language].WO_IN_PROGRESS }}</h2>'),
        (r'<h2>Work Order Complete</h2>', '<h2>{{ i18n[language].WO_COMPLETE }}</h2>'),
        (r'<div class="scrap-question">Were there any scrap parts\?</div>', '<div class="scrap-question">{{ i18n[language].SCRAP_QUESTION }}</div>'),
        
        # Modal buttons and text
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
    
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
    
    # Special handling for "out of" in good parts meta - need to handle the dynamic part
    # This is tricky because it's in JavaScript, so we'll handle it separately
    content = re.sub(
        r'<div id="good-parts-meta" class="gmeta">out of 0</div>',
        r'<div id="good-parts-meta" class="gmeta">{{ i18n[language].OUT_OF }} 0</div>',
        content
    )
    
    # Update JavaScript strings that use hardcoded text
    # Update updateState calls for machine and production states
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
    
    # Update goodPartsMeta text in JavaScript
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
    
    return content

def process_template(node):
    """Process a single ui_template node"""
    if node.get('type') != 'ui_template':
        return False
    
    format_content = node.get('format', '')
    if not format_content:
        return False
    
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
    full_content = replace_hardcoded_strings(full_content)
    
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
    
    # Backup original
    print("Creating backup...")
    with open('flows.json.backup2', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)
    
    # Save modified
    print("Saving modified flows.json...")
    with open('flows.json', 'w', encoding='utf-8') as f:
        json.dump(flows, f, indent=2, ensure_ascii=False)
    
    print("Done!")

if __name__ == '__main__':
    main()

