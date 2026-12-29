# -*- coding: utf-8 -*-
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dict import D

JS = r'''/* NeuroSploit web console — 中文汉化层 (zh.js)
 * 纯前端运行时翻译：不改动 app.js / server.js，不依赖 Rust 工具链。
 * 通过精确词典 + 少量模式规则翻译文本节点与属性，并用 MutationObserver 处理动态内容。
 */
(function () {
  'use strict';
  if (window.__NS_ZH_LOADED__) return;
  window.__NS_ZH_LOADED__ = true;

  var DICT = __DICT__;

  var SKIP_TAGS = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1, TEXTAREA: 1, CODE: 1, PRE: 1, SVG: 1, MATH: 1 };
  var ATTRS = ['placeholder', 'title', 'aria-label', 'alt'];

  var RULES = [
    [/^(\d+)\s*\/\s*(\d+)\s+agents$/, function (m) { return m[1] + ' / ' + m[2] + ' 个智能体'; }],
    [/^(\d+)\s*\/\s*\?\s+agents$/, function (m) { return m[1] + ' / ? 个智能体'; }],
    [/^(\d+)\s+findings?$/, function (m) { return m[1] + ' 个发现'; }],
    [/^(\d+)\s+agents?$/, function (m) { return m[1] + ' 个智能体'; }],
    [/^(\d+)\s+runs?$/, function (m) { return m[1] + ' 次运行'; }],
    [/^(\d+)\s+targets?$/, function (m) { return m[1] + ' 个目标'; }],
    [/^(\d+)\s+endpoints?$/, function (m) { return m[1] + ' 个端点'; }],
    [/^(\d+)\s+requests?$/, function (m) { return m[1] + ' 个请求'; }],
    [/^(\d+)\s+leads?$/, function (m) { return m[1] + ' 条线索'; }],
    [/^(\d+)\s+assets?$/, function (m) { return m[1] + ' 个资产'; }],
    [/^(\d+)\s+sessions?$/, function (m) { return m[1] + ' 个会话'; }],
    [/^(\d+)\s+hosts?$/, function (m) { return m[1] + ' 台主机'; }],
    [/^(\d+)\s+domains?$/, function (m) { return m[1] + ' 个域名'; }],
    [/^(\d+)\s+repos?(?:itories)?$/, function (m) { return m[1] + ' 个仓库'; }],
    [/^(\d+)\s+vulnerabilit(?:y|ies)$/, function (m) { return m[1] + ' 个漏洞'; }],
    [/^(\d+)\s+confirmed$/, function (m) { return m[1] + ' 个已确认'; }],
    [/^(\d+)\s+needs? review$/, function (m) { return m[1] + ' 个需复核'; }],
    [/^(\d+)\s+rejected$/, function (m) { return m[1] + ' 个已拒绝'; }],
    [/^(\d+)\s+criticals?$/, function (m) { return m[1] + ' 个严重'; }],
    [/^(\d+)\s+highs?$/, function (m) { return m[1] + ' 个高危'; }],
    [/^(\d+)\s+mediums?$/, function (m) { return m[1] + ' 个中危'; }],
    [/^(\d+)\s+lows?$/, function (m) { return m[1] + ' 个低危'; }],
    [/^(\d+)\s+infos?$/, function (m) { return m[1] + ' 个信息'; }],
    [/^(\d+)\s+tokens?\s+max$/, function (m) { return '最多 ' + m[1] + ' tokens'; }],
    [/^(\d+)\s+(second|sec|s)\s+ago$/, function (m) { return m[1] + ' 秒前'; }],
    [/^(\d+)\s+(minute|min|m)\s+ago$/, function (m) { return m[1] + ' 分钟前'; }],
    [/^(\d+)\s+(hour|h)\s+ago$/, function (m) { return m[1] + ' 小时前'; }],
    [/^(\d+)\s+(day|d)\s+ago$/, function (m) { return m[1] + ' 天前'; }],
    [/^(\d+)\s+(second|sec|s)$/, function (m) { return m[1] + ' 秒'; }],
    [/^(\d+)\s+(minute|min|m)$/, function (m) { return m[1] + ' 分钟'; }],
    [/^(\d+)\s+(hour|h)$/, function (m) { return m[1] + ' 小时'; }],
    [/^(\d+)\s+(day|d)$/, function (m) { return m[1] + ' 天'; }],
    [/^(\d+)\s+of\s+(\d+)$/, function (m) { return m[1] + ' / ' + m[2]; }],
    [/^(\d+)\s+more$/, function (m) { return '还有 ' + m[1] + ' 个'; }],
    [/^(\d+)\s+selected$/, function (m) { return '已选 ' + m[1] + ' 个'; }],
    [/^(\d+)\s+items?$/, function (m) { return m[1] + ' 项'; }],
    [/^(\d+)\s+steps?$/, function (m) { return m[1] + ' 步'; }],
    [/^(\d+)\s+files?$/, function (m) { return m[1] + ' 个文件'; }],
    [/^(\d+)\s+lines?$/, function (m) { return m[1] + ' 行'; }],
    [/^(\d+)\s+chars?$/, function (m) { return m[1] + ' 字符'; }],
    [/^(\d+)\s+bytes?$/, function (m) { return m[1] + ' 字节'; }],
    [/^(\d+)\s+results?$/, function (m) { return m[1] + ' 条结果'; }],
    [/^(\d+)\s+matches?$/, function (m) { return m[1] + ' 个匹配'; }],
    [/^(\d+)\s+issues?$/, function (m) { return m[1] + ' 个问题'; }],
    [/^(\d+)\s+projects?$/, function (m) { return m[1] + ' 个项目'; }],
    [/^(\d+)\s+pentests?$/, function (m) { return m[1] + ' 次渗透测试'; }],
    [/^(\d+)\s+tools?$/, function (m) { return m[1] + ' 个工具'; }],
    [/^(\d+)\s+models?$/, function (m) { return m[1] + ' 个模型'; }],
    [/^(\d+)\s+providers?$/, function (m) { return m[1] + ' 个提供商'; }],
    [/^(\d+)\s+keys?$/, function (m) { return m[1] + ' 个密钥'; }],
    [/^(\d+)\s+roles?$/, function (m) { return m[1] + ' 个角色'; }],
    [/^(\d+)\s+networks?$/, function (m) { return m[1] + ' 个网段'; }],
    [/^(\d+)\s+ports?$/, function (m) { return m[1] + ' 个端口'; }],
    [/^(\d+)\s+services?$/, function (m) { return m[1] + ' 个服务'; }],
    [/^(\d+)\s+chains?$/, function (m) { return m[1] + ' 条链'; }],
    [/^(\d+)\s+paths?$/, function (m) { return m[1] + ' 条路径'; }],
    [/^(\d+)\s+nodes?$/, function (m) { return m[1] + ' 个节点'; }],
    [/^(\d+)\s+edges?$/, function (m) { return m[1] + ' 条边'; }],
    [/^(\d+)\s+votes?$/, function (m) { return m[1] + ' 票'; }],
    [/^(\d+)\s+PoCs?$/, function (m) { return m[1] + ' 个 PoC'; }],
    [/^(\d+)\s+reports?$/, function (m) { return m[1] + ' 份报告'; }],
    [/^(\d+)\s+artifacts?$/, function (m) { return m[1] + ' 个产物'; }],
    [/^(\d+)\s+entries?$/, function (m) { return m[1] + ' 条记录'; }],
    [/^(\d+)\s+events?$/, function (m) { return m[1] + ' 个事件'; }],
    [/^(\d+)\s+tasks?$/, function (m) { return m[1] + ' 个任务'; }],
    [/^(\d+)\s+listeners?$/, function (m) { return m[1] + ' 个监听器'; }],
    [/^(\d+)\s+webshells?$/, function (m) { return m[1] + ' 个 WebShell'; }],
    [/^(\d+)\s+credentials?$/, function (m) { return m[1] + ' 个凭据'; }],
    [/^(\d+)\s+secrets?$/, function (m) { return m[1] + ' 个密钥'; }],
    [/^(\d+)\s+accounts?$/, function (m) { return m[1] + ' 个账号'; }],
    [/^(\d+)\s+users?$/, function (m) { return m[1] + ' 个用户'; }],
    [/^(\d+)\s+identities$/, function (m) { return m[1] + ' 个身份'; }],
    [/^(\d+)\s+identit(?:y)$/, function (m) { return m[1] + ' 个身份'; }],
    [/^(\d+)\s+domains? found$/, function (m) { return '发现 ' + m[1] + ' 个域名'; }],
    [/^(\d+)\s+subdomains?$/, function (m) { return m[1] + ' 个子域名'; }],
    [/^(\d+)\s+subdomains? found$/, function (m) { return '发现 ' + m[1] + ' 个子域名'; }],
    [/^(\d+)\s+endpoints? found$/, function (m) { return '发现 ' + m[1] + ' 个端点'; }],
    [/^(\d+)\s+findings? found$/, function (m) { return '发现 ' + m[1] + ' 个发现'; }],
    [/^(\d+)\s+highs?,\s*(\d+)\s+mediums?,\s*(\d+)\s+lows?$/, function (m) { return m[1] + ' 高, ' + m[2] + ' 中, ' + m[3] + ' 低'; }],
    [/^(\d+)\s+shown$/, function (m) { return '显示 ' + m[1] + ' 项'; }],
    [/^(\d+)\s+installed$/, function (m) { return m[1] + ' 个已安装'; }],
    [/^LiteLLM \(proxy\) · (.+)$/, function (m) { return 'LiteLLM（代理）· ' + m[1]; }],
    [/^(\d+)\s+of\s+(\d+)\s+done$/, function (m) { return m[1] + ' / ' + m[2] + ' 已完成'; }],
    [/^(\d+)\s+confirmed\s+·\s+(\d+)\s+in review$/, function (m) { return m[1] + ' 已确认 · ' + m[2] + ' 复核中'; }],
    [/^(\d+)\s+critical\s+·\s+(\d+)\s+high\s+·\s+(\d+)\s+medium\s+·\s+(\d+)\s+low$/, function (m) { return m[1] + ' 严重 · ' + m[2] + ' 高 · ' + m[3] + ' 中 · ' + m[4] + ' 低'; }],
    [/^(\d+)\s+agents?\s+·\s+(\d+)\s+pinned$/, function (m) { return m[1] + ' 个智能体 · ' + m[2] + ' 个已固定'; }],
    [/^Step\s+(\d+)\s+of\s+(\d+)\s+·\s+(.+)$/, function (m) { var n = translate(m[3]); return '第 ' + m[1] + ' 步 / 共 ' + m[2] + ' 步 · ' + n; }],
    [/^(.+?)\s+\((\d+)\/(\d+)\)$/, function (m) { var n = translate(m[1]); return n + ' (' + m[2] + '/' + m[3] + ')'; }]
  ];

  function translate(raw) {
    if (typeof raw !== 'string' || !raw) return raw;
    var t = raw.trim();
    if (!t) return raw;
    if (Object.prototype.hasOwnProperty.call(DICT, t)) {
      return raw.replace(t, DICT[t]);
    }
    for (var i = 0; i < RULES.length; i++) {
      var m = t.match(RULES[i][0]);
      if (m) return raw.replace(t, RULES[i][1](m));
    }
    return raw;
  }

  function skip(el) {
    if (!el || el.nodeType !== 1) return false;
    if (SKIP_TAGS[el.tagName]) return true;
    if (el.isContentEditable) return true;
    if (el.getAttribute && el.getAttribute('data-no-zh') !== null) return true;
    if (el.closest && el.closest('[data-no-zh], script, style, noscript, textarea, code, pre, svg')) return true;
    return false;
  }

  function doText(node) {
    if (!node || node.nodeType !== 3) return;
    var p = node.parentElement;
    if (p && skip(p)) return;
    var v = node.nodeValue;
    if (!v || !/[A-Za-z]/.test(v)) return;
    var nv = translate(v);
    if (nv !== v) node.nodeValue = nv;
  }

  function doAttrs(el) {
    if (!el || el.nodeType !== 1) return;
    if (skip(el)) return;
    for (var i = 0; i < ATTRS.length; i++) {
      var a = ATTRS[i];
      var v = el.getAttribute && el.getAttribute(a);
      if (v && /[A-Za-z]/.test(v)) {
        var nv = translate(v);
        if (nv !== v) el.setAttribute(a, nv);
      }
    }
    if (el.tagName === 'INPUT' && (el.type === 'button' || el.type === 'submit' || el.type === 'reset')) {
      var val = el.value;
      if (val && /[A-Za-z]/.test(val)) {
        var nvv = translate(val);
        if (nvv !== val) el.value = nvv;
      }
    }
  }

  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { doText(root); return; }
    if (root.nodeType !== 1 && root.nodeType !== 9 && root.nodeType !== 11) return;
    if (root.nodeType === 1) { doAttrs(root); if (skip(root)) return; }
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, null);
    var n;
    while ((n = walker.nextNode())) {
      if (n.nodeType === 3) doText(n);
      else doAttrs(n);
    }
  }

  function translateTitle() {
    if (document.title && /[A-Za-z]/.test(document.title)) {
      var t = document.title;
      if (t === 'NeuroSploit — Login') document.title = 'NeuroSploit — 登录';
      else if (t === 'NeuroSploit') document.title = 'NeuroSploit';
    }
  }

  function start() {
    translateTitle();
    walk(document.body || document.documentElement);
    var mo = new MutationObserver(function (muts) {
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        if (m.type === 'childList') {
          for (var j = 0; j < m.addedNodes.length; j++) walk(m.addedNodes[j]);
        } else if (m.type === 'characterData') {
          doText(m.target);
        } else if (m.type === 'attributes') {
          doAttrs(m.target);
        }
      }
    });
    mo.observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
    // 兜底：部分视图在定时器里重绘，低频补扫
    setInterval(function () { walk(document.body); }, 1500);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
'''

out = JS.replace('__DICT__', json.dumps(D, ensure_ascii=False, indent=0))
dest = os.path.expanduser('~/.neurosploit-app/web/public/zh.js')
open(dest, 'w', encoding='utf-8').write(out)
print('wrote', dest, len(out), 'bytes,', len(D), 'entries')
