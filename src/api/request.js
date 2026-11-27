"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.mockRequest = mockRequest;
const MOCK_DELAY = 60;
function mockRequest(payload, opts) {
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
