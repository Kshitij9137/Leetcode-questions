/**
 * @param {Function} fn
 * @param {number} t milliseconds
 * @return {Function}
 */
var debounce = function(fn, t) {
    let timerId = null;
    
    return function(...args) {
        // Clear any existing timer so the previous call is cancelled
        clearTimeout(timerId);
        
        // Schedule the function execution after 't' milliseconds with latest arguments
        timerId = setTimeout(() => {
            fn(...args);
        }, t);
    };
};