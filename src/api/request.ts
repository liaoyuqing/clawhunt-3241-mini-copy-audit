// 接口桩：S3-MINI（会员小程序 v1）未就绪，这里用 mock 取代真实后端。
// 对接点：把 MOCK 换成 wx.request 指向 app.globalData.apiBase 即可，返回结构保持一致。
export interface Envelope<T> {
  ok: boolean;
  data: T | null;
  message?: string;
}

const MOCK_DELAY = 60;

export function mockRequest<T>(payload: T, opts?: { fail?: boolean; message?: string }): Promise<Envelope<T>> {
  return new Promise((resolve) => {
    setTimeout(() => {
      if (opts && opts.fail) {
        resolve({ ok: false, data: null, message: opts.message || '操作失败' });
        return;
      }
      resolve({ ok: true, data: payload });
    }, MOCK_DELAY);
  });
}
