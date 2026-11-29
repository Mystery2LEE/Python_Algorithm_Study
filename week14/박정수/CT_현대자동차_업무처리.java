package week14.박정수;

public

import java.util.*;
import java.io.*;

class Main
{    
    static int N;
    static Queue<Integer>[] q;
    
    public static void main(String args[]) throws Exception    {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st = new StringTokenizer(br.readLine());
        
        int H = Integer.parseInt(st.nextToken());
        int K = Integer.parseInt(st.nextToken());
        int R = Integer.parseInt(st.nextToken());
        
        int leafCount = (int) Math.pow(2, H);
        //4 - 2  = 1부터?
        N = (int) Math.pow(2, H + 1);
        q = new LinkedList[N];
        for(int i = 0; i < N;  i++) {
            q[i] = new LinkedList<>();
        }
        
        for (int i = 0; i < leafCount; i++) {
            st = new StringTokenizer(br.readLine());
            for (int j = 0; j < K; j++) {
                int task = Integer.parseInt(st.nextToken());
                q[N - leafCount + i].add(task);
                //여기서 이제 루트노드에 넣어줘야하는데 루트 노드 인덱스 기준이 되는거 뭐더라?
                //
            }
        } 
        
        int answer = 0; 
        
        //이게 맞는건가요? d1씩 추가해야돼?
        //봐봐 홀수일때 -> 왼쪽, 짝수일때 -> 오른쪽 이게 근데 하루만에 전부 다올라가는거임? 이해가안되는데
        //하루만에 다올라가는거면 1일때 들어갔겠지? 그러면 컷
        for(int i = 2; i <= R; i++) {
            //루트부터 시작해서 하나씩 끌어올려야할듯?
            dfs(i % 2 != 0,1); // ㅇㅋㅇㅋ
            if(q[1].isEmpty()) continue;
            answer += q[1].poll();
        }
        
        System.out.println(answer);
    }
    
    public static void dfs(boolean odd, int idx) {
        //종료 조건
        if(idx * 2 >= N) return;
        
        int child = odd ? idx * 2 : idx * 2 + 1;
        //홀수이면 왼쪽 자식 노드에서 가져와야하죠? 
        if(!q[child].isEmpty()) {
            q[idx].add(q[child].poll());
        }
        
        dfs(odd, idx * 2);
        dfs(odd, idx * 2 + 1);
    }
}{

}
