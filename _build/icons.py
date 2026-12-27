def ico(path, size=19):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>'


up = ico("M5 19 19 5M6 5h13v13", 16)
right = ico("M4 12h16m-7-7 7 7-7 7")
down = ico("M12 3v17m-7-7 7 7 7-7")
star = '<svg viewBox="0 0 16 16" width="16" height="16" fill="currentColor"><path d="M7 0h2v4h2v2h2v1h3v2h-3v1h-2v2H9v4H7v-4H5v-2H3V9H0V7h3V6h2V4h2z"/></svg>'
google = '<svg width="20" height="23" viewBox="0 0 20 23"><path d="M1 1L11.6 11.5 1 22Z" fill="#39bbff"/><path d="M1 1L14.5 8.5 11.6 11.5Z" fill="#46e497"/><path d="M1 22L14.5 14.5 11.6 11.5Z" fill="#ff525b"/><path d="M14.5 8.5L20 11.5 14.5 14.5 11.6 11.5Z" fill="#ffcf4c"/></svg>'
logo = """<b class="brand"><svg width="38" height="34" viewBox="0 0 38 34" fill="#64f3d2"><path d="M0 33v-8h4v-8h4V9h4V1h12v8h-4v8h-4v8h-4v8z"/><path d="M18 33v-7h4v-8h4v-6h3v6h4v8h4v7z" fill="#a396ff"/></svg>Aeolian<span>codelab</span></b>"""
search = ico("M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6")
