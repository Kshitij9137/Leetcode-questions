var debounce = function(fn, t) {
    var timerId;
    
    return function(...args) {
        clearTimeout(timerId);
        
        timerId = setTimeout(() => {
            fn(...args);
        }, t);
    };
};