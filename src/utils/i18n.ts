// 词条唯一来源是 src/locales/zh-CN/*.json；构建期由 scripts/build_locales.py 生成 locale-zh.ts，
// 运行时不读文件，避免小程序端 require json 的兼容问题。改文案请改 JSON 后重跑构建脚本。
import { ZH } from './locale-zh';

export type Dict = { [key: string]: string };

let dict: Dict = ZH;

export function loadLocales(): void {
  dict = ZH;
}

export function t(key: string, params?: { [k: string]: string | number }): string {
  const raw = dict[key];
  const text = raw === undefined ? key : raw;
  if (!params) {
    return text;
  }
  return text.replace(/\{(\w+)\}/g, (m, name: string) =>
    params[name] === undefined ? m : String(params[name]));
}

export function hasKey(key: string): boolean {
  return dict[key] !== undefined;
}
