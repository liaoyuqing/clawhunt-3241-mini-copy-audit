"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.loadLocales = loadLocales;
exports.t = t;
exports.hasKey = hasKey;
// 词条唯一来源是 src/locales/zh-CN/*.json；构建期由 scripts/build_locales.py 生成 locale-zh.ts，
// 运行时不读文件，避免小程序端 require json 的兼容问题。改文案请改 JSON 后重跑构建脚本。
const locale_zh_1 = require("./locale-zh");
let dict = locale_zh_1.ZH;
function loadLocales() {
    dict = locale_zh_1.ZH;
}
function t(key, params) {
    const raw = dict[key];
    const text = raw === undefined ? key : raw;
    if (!params) {
        return text;
    }
    return text.replace(/\{(\w+)\}/g, (m, name) => params[name] === undefined ? m : String(params[name]));
}
function hasKey(key) {
    return dict[key] !== undefined;
}
