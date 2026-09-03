class Solution {
public:
    int peakIndexInMountainArray(vector<int>& arr) {
    int st = 0, end = arr.size() - 1;
    while (st < end) {
        int mid = st + (end - st) / 2;
        if (arr[mid] < arr[mid + 1]) {
            // peak is on the right
            st = mid + 1;
        } else {
            // peak is on the left or at mid
            end = mid;
        }
    }
    return st; // st == end is the peak index
}

};