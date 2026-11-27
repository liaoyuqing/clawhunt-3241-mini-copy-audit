// 最小化小程序宿主 API 声明：不依赖 @types/wechat-miniprogram，保证离线 `tsc --noEmit` 可跑。
declare function App(options: any): void;
declare function Page(options: any): void;
declare function Component(options: any): void;
declare function getApp<T = any>(): T;
declare function getCurrentPages(): any[];
declare const wx: any;
declare const console: { log: (...args: any[]) => void; warn: (...args: any[]) => void; error: (...args: any[]) => void };
declare function setTimeout(fn: () => void, ms?: number): number;
declare function clearTimeout(id: number): void;
