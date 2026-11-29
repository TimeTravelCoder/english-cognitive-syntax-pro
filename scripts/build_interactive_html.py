# -*- coding: utf-8 -*-
"""Generate the paperless interactive HTML edition of 英语认知句法练习全书
from 排版成品/英语认知句法练习全书（排版版）.html, converting every answer-space
writing area into an auto-saved interactive textarea with a fixed top progress toolbar.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '排版成品/英语认知句法练习全书（排版版）.html'
OUT = ROOT / '排版成品/英语认知句法练习全书（在线无纸化交互版）.html'

INTERACTIVE_CSS = """<style id="interactive-style">
/* 无纸化键盘交互作答版 专属增强样式 */
:root {
  --app-primary: #153955;
  --app-accent: #205775;
  --app-bg: #eef2f6;
  --app-card: #ffffff;
  --app-border: #cbdde9;
  --app-focus: #1d72b8;
  --app-success: #1e7e34;
  --app-warning: #b05a12;
}
body {
  padding-top: 68px !important;
}
.interactive-toolbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 56px;
  background: rgba(255, 255, 255, 0.96);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border-bottom: 2px solid #b8d0e0;
  box-shadow: 0 4px 16px rgba(21, 57, 85, 0.08);
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 0 24px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
}
.toolbar-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}
.toolbar-icon {
  font-size: 1.2rem;
}
.toolbar-title {
  font-weight: 700;
  font-size: 12pt;
  color: var(--app-primary);
  letter-spacing: 0.4px;
  white-space: nowrap;
}
.badge {
  font-size: 8.5pt;
  padding: 2px 8px;
  border-radius: 12px;
  font-weight: 600;
  white-space: nowrap;
  transition: all 0.25s ease;
}
.badge-saved {
  background: #e6f4ea;
  color: #137333;
  border: 1px solid #ceead6;
}
.badge-saving {
  background: #fef7e0;
  color: #b06000;
  border: 1px solid #fce8b2;
}
.toolbar-progress-box {
  flex: 0 1 340px;
  display: flex;
  flex-direction: column;
  gap: 3px;
}
.progress-info {
  display: flex;
  justify-content: space-between;
  font-size: 8.5pt;
  color: #4a6174;
}
.progress-bar-bg {
  width: 100%;
  height: 8px;
  background: #e2ecf3;
  border-radius: 4px;
  overflow: hidden;
}
.progress-bar-fill {
  width: 0%;
  height: 100%;
  background: linear-gradient(90deg, #205775, #2b88bc);
  border-radius: 4px;
  transition: width 0.25s ease;
}
.toolbar-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}
.btn {
  padding: 6px 12px;
  font-size: 8.5pt;
  font-weight: 600;
  border-radius: 6px;
  border: 1px solid transparent;
  cursor: pointer;
  transition: all 0.15s ease;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-family: inherit;
  white-space: nowrap;
}
.btn-secondary {
  background: #f0f5f9;
  border-color: #cbdde9;
  color: #205775;
}
.btn-secondary:hover {
  background: #e0ecf4;
  border-color: #9cbdd4;
}
.btn-danger {
  background: #fdf2f2;
  border-color: #f8b4b4;
  color: #9b1c1c;
}
.btn-danger:hover {
  background: #fde8e8;
  border-color: #f98080;
}
.exercise-item {
  transition: box-shadow 0.2s ease, border-color 0.2s ease;
}
.exercise-item.has-answered {
  border-left: 4px solid #28a745 !important;
  padding-left: 14px;
}
.answer-space {
  margin-top: 0.85em;
  border: 1.5px solid #cbdde9 !important;
  border-radius: 6px !important;
  background: #fafcfe !important;
  padding: 10px 14px 12px !important;
  box-shadow: 0 1px 4px rgba(21, 57, 85, 0.03);
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
.answer-space:focus-within {
  border-color: var(--app-focus) !important;
  background: #ffffff !important;
  box-shadow: 0 0 0 3px rgba(29, 114, 184, 0.15) !important;
}
.answer-header-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
  border-bottom: 1px dashed #d5e3ed;
  padding-bottom: 5px;
}
.answer-label {
  font: 700 9pt "Microsoft YaHei", sans-serif !important;
  color: #205775 !important;
  letter-spacing: 0.05em !important;
  margin-bottom: 0 !important;
}
.answer-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}
.btn-mini {
  padding: 2px 7px;
  font-size: 8pt;
  font-weight: 600;
  border-radius: 4px;
  border: 1px solid #cbdde9;
  background: #ffffff;
  color: #31587a;
  cursor: pointer;
  transition: all 0.15s ease;
}
.btn-mini:hover {
  background: #edf5fa;
  border-color: #9fc1da;
  color: #153955;
}
.char-counter {
  font-size: 8pt;
  color: #7992a5;
  font-variant-numeric: tabular-nums;
}
.interactive-textarea {
  width: 100%;
  border: 1px solid #d0dfea;
  border-radius: 4px;
  padding: 10px 12px;
  font-family: Consolas, "Times New Roman", "Microsoft YaHei", serif;
  font-size: 11pt;
  line-height: 1.65;
  color: #1a2734;
  background: #ffffff;
  resize: vertical;
  min-height: 75px;
  box-sizing: border-box;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
  outline: none;
}
.interactive-textarea:focus {
  border-color: #205775;
  box-shadow: 0 0 0 2px rgba(32, 87, 117, 0.12);
}
.interactive-textarea::placeholder {
  color: #9cb1c1;
  font-style: italic;
  font-size: 10pt;
}
@media (max-width: 780px) {
  .toolbar-progress-box { display: none; }
  .interactive-toolbar { padding: 0 12px; }
}
@media print {
  .interactive-toolbar { display: none !important; }
  body { padding-top: 0 !important; }
  .btn-mini, .char-counter { display: none !important; }
  .interactive-textarea {
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
    resize: none !important;
  }
}
</style>"""

INTERACTIVE_SCRIPT = """<script>
(function() {
  'use strict';

  const STORAGE_KEY = 'EN_COG_SYNTAX_PRACTICE_ANSWERS_V1';
  let answersData = {};

  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      answersData = JSON.parse(raw);
    }
  } catch (e) {
    console.error('Failed to load local practice answers:', e);
  }

  const textareas = document.querySelectorAll('.interactive-textarea');
  const answeredCountEl = document.getElementById('answered-count');
  const totalCountEl = document.getElementById('total-count');
  const progressPercentEl = document.getElementById('progress-percent');
  const progressBarFillEl = document.getElementById('progress-bar-fill');
  const saveStatusBadge = document.getElementById('save-status-badge');
  const totalCount = textareas.length;
  if (totalCountEl) totalCountEl.textContent = totalCount;

  function updateProgress() {
    let count = 0;
    textareas.forEach(ta => {
      const v = answersData[ta.dataset.qid];
      if (v && v.trim().length > 0) count++;
    });
    if (answeredCountEl) answeredCountEl.textContent = count;
    const percent = totalCount > 0 ? Math.round((count / totalCount) * 100) : 0;
    if (progressPercentEl) progressPercentEl.textContent = percent + '%';
    if (progressBarFillEl) progressBarFillEl.style.width = percent + '%';
  }

  let saveTimer = null;
  function triggerSaveStatus(isSaving) {
    if (!saveStatusBadge) return;
    if (isSaving) {
      saveStatusBadge.className = 'badge badge-saving';
      saveStatusBadge.textContent = '💾 正在保存...';
    } else {
      saveStatusBadge.className = 'badge badge-saved';
      saveStatusBadge.textContent = '✅ 已实时保存';
    }
  }

  function saveToLocalStorage() {
    triggerSaveStatus(true);
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(answersData));
    } catch (e) {
      console.warn('LocalStorage save quota exceeded or disabled:', e);
    }
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      triggerSaveStatus(false);
    }, 350);
  }

  textareas.forEach(textarea => {
    const qid = textarea.dataset.qid;
    const charCountEl = document.getElementById('char-count-' + qid);
    const exerciseItem = textarea.closest('.exercise-item');

    if (answersData[qid]) {
      textarea.value = answersData[qid];
      if (charCountEl) charCountEl.textContent = textarea.value.length + ' 字符';
      if (exerciseItem && textarea.value.trim().length > 0) {
        exerciseItem.classList.add('has-answered');
      }
    }

    textarea.addEventListener('input', () => {
      const val = textarea.value;
      answersData[qid] = val;
      if (charCountEl) charCountEl.textContent = val.length + ' 字符';
      if (exerciseItem) {
        if (val.trim().length > 0) exerciseItem.classList.add('has-answered');
        else exerciseItem.classList.remove('has-answered');
      }
      updateProgress();
      saveToLocalStorage();
    });
  });

  updateProgress();

  document.querySelectorAll('.btn-clear-single').forEach(btn => {
    btn.addEventListener('click', () => {
      const qid = btn.dataset.target;
      const ta = document.getElementById('textarea-' + qid);
      if (ta && ta.value) {
        if (confirm('确认清空第 [' + qid + '] 题的作答内容？')) {
          ta.value = '';
          delete answersData[qid];
          const charCountEl = document.getElementById('char-count-' + qid);
          if (charCountEl) charCountEl.textContent = '0 字符';
          const exerciseItem = ta.closest('.exercise-item');
          if (exerciseItem) exerciseItem.classList.remove('has-answered');
          updateProgress();
          saveToLocalStorage();
        }
      }
    });
  });

  const clearAllBtn = document.getElementById('btn-clear-all');
  if (clearAllBtn) {
    clearAllBtn.addEventListener('click', () => {
      if (confirm('⚠️ 警告：确认要清空全书所有已输入的作答记录吗？此操作无法撤销！建议先点击“导出作答”备份。')) {
        answersData = {};
        localStorage.removeItem(STORAGE_KEY);
        textareas.forEach(ta => {
          ta.value = '';
          const qid = ta.dataset.qid;
          const charCountEl = document.getElementById('char-count-' + qid);
          if (charCountEl) charCountEl.textContent = '0 字符';
          const exerciseItem = ta.closest('.exercise-item');
          if (exerciseItem) exerciseItem.classList.remove('has-answered');
        });
        updateProgress();
        triggerSaveStatus(false);
        alert('所有作答已全部清空。');
      }
    });
  }

  const exportBtn = document.getElementById('btn-export-answers');
  if (exportBtn) {
    exportBtn.addEventListener('click', () => {
      const exportObj = {
        title: '英语认知句法练习全书_作答备份',
        exportedAt: new Date().toISOString(),
        totalQuestions: totalCount,
        totalAnswered: Object.values(answersData).filter(v => v && v.trim()).length,
        answers: answersData
      };
      const blob = new Blob([JSON.stringify(exportObj, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = '英语认知句法练习全书_做题备份_' + new Date().toISOString().slice(0, 10) + '.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    });
  }

  const importBtn = document.getElementById('btn-import-answers');
  const importInput = document.getElementById('file-import-input');
  if (importBtn && importInput) {
    importBtn.addEventListener('click', () => importInput.click());
    importInput.addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (evt) => {
        try {
          const data = JSON.parse(evt.target.result);
          if (data && data.answers) {
            answersData = Object.assign({}, answersData, data.answers);
            localStorage.setItem(STORAGE_KEY, JSON.stringify(answersData));
            textareas.forEach(ta => {
              const qid = ta.dataset.qid;
              if (answersData[qid]) {
                ta.value = answersData[qid];
                const charCountEl = document.getElementById('char-count-' + qid);
                if (charCountEl) charCountEl.textContent = ta.value.length + ' 字符';
                const exerciseItem = ta.closest('.exercise-item');
                if (exerciseItem && ta.value.trim().length > 0) {
                  exerciseItem.classList.add('has-answered');
                }
              }
            });
            updateProgress();
            alert('🎉 成功导入 ' + Object.keys(data.answers).length + ' 题的作答记录！');
          } else {
            alert('导入失败：未找到有效的作答数据结构。');
          }
        } catch (err) {
          alert('解析备份文件出错：' + err.message);
        }
        importInput.value = '';
      };
      reader.readAsText(file);
    });
  }
})();
</script>"""


def main():
    html = SRC.read_text(encoding='utf-8')
    assert '</head><body>' in html, 'Missing </head><body> marker'
    assert html.rstrip().endswith('</body></html>'), 'Missing trailing </body></html>'

    answer_re = re.compile(
        r'<div class="answer-space" data-question="([^"]+)" data-lines="(\d+)"[^>]*>'
        r'<div class="answer-label">[^<]*</div>(?:<div class="writing-line"></div>)+</div>'
    )
    matches = answer_re.findall(html)
    total_spaces = len(re.findall(r'class="answer-space"', html))
    assert len(matches) == total_spaces and total_spaces > 0, (len(matches), total_spaces)

    def repl(m: re.Match) -> str:
        qid, lines = m.group(1), m.group(2)
        return (
            f'<div class="answer-space interactive-mode" data-question="{qid}" data-lines="{lines}" aria-label="交互作答区">'
            f'<div class="answer-header-bar"><div class="answer-label">✏️ 在线作答区 · 题号 [{qid}]</div>'
            f'<div class="answer-actions"><span class="char-counter" id="char-count-{qid}">0 字符</span>'
            f'<button type="button" class="btn-mini btn-clear-single" data-target="{qid}" title="清空本题作答">清空本题</button>'
            f'</div></div>'
            f'<textarea class="interactive-textarea" id="textarea-{qid}" data-qid="{qid}" rows="{lines}" '
            f'placeholder="在此直接输入您的作答内容（支持多行输入，内容将自动保存在浏览器本地）..."></textarea></div>'
        )

    toolbar_html = (
        f'<header class="interactive-toolbar">'
        f'<div class="toolbar-brand"><span class="toolbar-icon">✏️</span>'
        f'<span class="toolbar-title">英语认知句法练习全书 · 无纸化交互作答版</span>'
        f'<span class="badge badge-saved" id="save-status-badge">✅ 本地自动保存就绪</span></div>'
        f'<div class="toolbar-progress-box">'
        f'<div class="progress-info"><span>作答进度：<strong id="answered-count">0</strong> / <span id="total-count">{total_spaces}</span> 题</span>'
        f'<span id="progress-percent">0%</span></div>'
        f'<div class="progress-bar-bg"><div class="progress-bar-fill" id="progress-bar-fill"></div></div>'
        f'</div>'
        f'<div class="toolbar-actions">'
        f'<button type="button" class="btn btn-secondary" id="btn-export-answers">导出作答</button>'
        f'<button type="button" class="btn btn-secondary" id="btn-import-answers">导入备份</button>'
        f'<input type="file" id="file-import-input" accept=".json" style="display:none">'
        f'<button type="button" class="btn btn-danger" id="btn-clear-all">清空全部</button>'
        f'</div></header>'
    )

    out_html = html.replace(
        '<title>英语认知句法练习全书</title>',
        '<title>英语认知句法练习全书（无纸化交互作答版）</title>',
        1,
    )
    out_html = out_html.replace('</head><body>', f'{INTERACTIVE_CSS}</head><body>{toolbar_html}', 1)
    out_html, n_replaced = answer_re.subn(repl, out_html)
    assert n_replaced == total_spaces, (n_replaced, total_spaces)

    end_idx = out_html.rfind('</body></html>')
    out_html = out_html[:end_idx] + INTERACTIVE_SCRIPT + '\n</body></html>\n'

    OUT.write_text(out_html, encoding='utf-8')
    print(f'Generated interactive HTML: {OUT.name} ({n_replaced} interactive textareas, {OUT.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
