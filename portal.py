"""Auspify Internship Portal - mounts six independent Flask applications."""
import importlib.util
import os
import sys
from pathlib import Path
from flask import Flask, render_template_string
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.wrappers import Response

ROOT = Path(__file__).resolve().parent
PROJECTS = ROOT / 'projects'

portal = Flask(__name__)
portal.secret_key = os.environ.get('SECRET_KEY', 'replace-this-secret-before-deployment')

PROJECTS_INFO = [
    ('01', 'Student Management System', 'Manage student profiles, update records and search students.', 'graduation-cap', '/student'),
    ('02', 'Library Management System', 'Manage books, issue and return transactions, and reports.', 'book-open', '/library'),
    ('03', 'Inventory Management System', 'Track products, stock levels, low-stock alerts and reports.', 'boxes', '/inventory'),
    ('04', 'Employee Management System', 'Maintain employee records, departments, search and reports.', 'users', '/employee'),
    ('05', 'Online Examination System', 'Run assessments, calculate scores and review performance.', 'clipboard-check', '/exam'),
    ('06', 'Task Management App', 'Organize tasks, deadlines, priorities and progress.', 'list-checks', '/tasks'),
]

HOME = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Auspify | Internship Projects</title><style>
:root{--navy:#101b38;--blue:#2864e8;--muted:#65718a;--line:#e6eaf2;--bg:#f5f7fc}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--navy);font:15px/1.5 Inter,Segoe UI,Arial,sans-serif}
header{background:linear-gradient(120deg,#101b38,#203c78);color:#fff;padding:34px max(22px,calc((100% - 1120px)/2)) 42px}
.brand{font-weight:800;letter-spacing:.16em;font-size:13px;color:#a9c5ff}.hero{max-width:1120px;margin:28px auto 0}.hero h1{font-size:clamp(30px,5vw,48px);line-height:1.08;margin:8px 0 12px}.hero p{color:#d5def2;max-width:650px;margin:0}
main{max-width:1120px;margin:34px auto;padding:0 22px 45px}.section-head{display:flex;align-items:end;justify-content:space-between;gap:12px;margin-bottom:18px}.section-head h2{margin:0;font-size:22px}.section-head span{color:var(--muted);font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:16px}.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:21px;box-shadow:0 8px 26px #1b2a4a0a;display:flex;flex-direction:column;min-height:205px}.num{font-size:12px;font-weight:800;color:var(--blue);letter-spacing:.1em}.card h3{font-size:18px;margin:12px 0 7px}.card p{color:var(--muted);margin:0 0 18px;flex:1}.go{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;background:var(--blue);color:#fff;padding:10px 15px;border-radius:9px;font-weight:700;width:max-content}.go:hover{background:#174dc7}.note{margin-top:22px;color:var(--muted);font-size:13px}.foot{margin-top:28px;padding-top:18px;border-top:1px solid var(--line);color:var(--muted);font-size:12px}
@media(max-width:520px){header{padding:25px 20px 32px}.hero{margin-top:22px}.section-head{display:block}.section-head span{display:block;margin-top:4px}}
</style></head><body><header><div class="brand">AUSPIFY TECHNOLOGIES</div><div class="hero"><div style="font-size:12px;letter-spacing:.14em;color:#a9c5ff;font-weight:700">SOFTWARE DEVELOPMENT INTERNSHIP</div><h1>Project Workspace</h1><p>Six practical software applications in one place. Select a project below to open its dedicated workspace.</p></div></header>
<main><div class="section-head"><h2>Internship Projects</h2><span>6 applications · Responsive dashboard</span></div><div class="grid">{% for p in projects %}<article class="card"><div class="num">PROJECT {{p[0]}}</div><h3>{{p[1]}}</h3><p>{{p[2]}}</p><a class="go" href="{{p[4]}}">Open project →</a></article>{% endfor %}</div><div class="note">Demo portal for the Auspify Technologies software development internship.</div><div class="foot">© 2026 Auspify Internship Projects · Built with Python and Flask</div></main></body></html>'''

@portal.get('/')
def home():
    return render_template_string(HOME, projects=PROJECTS_INFO)

@portal.get('/healthz')
def health():
    return {'status': 'ok', 'projects': 6}

mounts = {}
for folder, prefix in [
    ('student_management_system', '/student'),
    ('library_management_system', '/library'),
    ('inventory_management_system', '/inventory'),
    ('employee_management_system', '/employee'),
    ('online_examination_system', '/exam'),
    ('task_management_app', '/tasks'),
]:
    path = PROJECTS / folder / 'app.py'
    spec = importlib.util.spec_from_file_location('auspify_' + folder, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    mounts[prefix] = module.app

application = DispatcherMiddleware(portal, mounts)

if __name__ == '__main__':
    from werkzeug.serving import run_simple
    run_simple('0.0.0.0', int(os.environ.get('PORT', '5000')), application, use_reloader=False)
