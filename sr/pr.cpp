#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;
const ll mod = 1000000009;

int main() {
    // 入力出力の高速化
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    deque<pair<ll,ll>> a;
    ll q; cin >> q;
    rep(i,q){
        ll r; cin >> r;
        if(r==1){
            ll c,x; cin >> c >> x;
            a.push_back({x,c});
        }
        else {
            ll k; cin >> k;
            ll ans=0;
            while(k){
            if(a.front().second<=k){
                ans+=a.front().second*a.front().first;
                k-=a.front().second;
                a.pop_front();
            }
            else {
                ans+=a.front().first*k;
                a.front().second-=k;
                k=0;
            }
        }
        cout << ans << endl;
    }
}
    return 0;
}