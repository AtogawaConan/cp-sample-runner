
#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;

// 一次元累積和
// S[i] = a[0] から a[i-1] までの合計
//&==参照==値をコピーしないで直接見て使うので処理スピード早い

vector<ll>prefix_sum_1d(const vector<ll>&a) {
    ll n=a.size();
    vector<ll> s(n+1,0);

    rep(i,n)s[i+1]=s[i]+a[i];
    

    return s;
}

// 半開区間 [l, r) の区間和
ll query_sum_1d(ll l,ll r,const vector<ll>&s) {
    return s[r]-s[l];
}
//intmain(){vector<ll> s = prefix_sum_1d(a); query_sum_1d(1, 3, s) }