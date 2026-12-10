#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;

// 前処理を行う[0,H)x[0,W)
vector<vector<ll>> prefix_sum_2d(vector<vector<ll>> const &a) {
    ll H=a.size();
    ll W=a[0].size();
    vector<vector<ll>> s(H+1,vector<ll>(W+1,0));
   repp(h,H){
    repp(w,W){
      s[h][w]=a[h-1][w-1]+s[h-1][w]+s[h][w-1]-s[h-1][w-1];
    }
   }
   return s;
}

// [h1,h2)×[w1,w2) の区間和を求める
ll query_sum_2d(ll h1, ll h2, ll w1, ll w2, vector<vector<ll>> const &S) {
    return S[h2][w2] - S[h1][w2] - S[h2][w1] + S[h1][w1];
}
//int main(){ vector<vector<ll>> s=prefix_sum_2d(a);}

