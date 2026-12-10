#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;

//最大公約数
int gcd(int a, int b) {
    return b ? gcd(b, a%b) : a;
}
//n個の最大公約数
int ngcd(vector<int> a){
    int res;
    res = a[0];
    for(int i = 1; i < a.size() && res != 1; i++) {
        res = gcd(a[i], res);
    }
    return res;
}
//最小公倍数
int lcm(int a, int b) {
    return a / gcd(a, b) * b;
}
//n個の最小公倍数
int nlcm(vector<int> numbers) {
    int res;
    res = numbers[0];
    for (int i = 1; i < numbers.size(); i++) {
        res = lcm(res, numbers[i]);
    }
    return res;
}

