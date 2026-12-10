// Bloque V1
`timescale 1ns/1ps

module tb_hunt_tcu;
    logic               clk = 1'b0;
    logic               rst_n = 1'b0;
    logic        [1:0]  mode_sel;
    logic signed [31:0] x_raw, y_raw;
    logic signed [31:0] res_a, res_b;
    logic               overflow_flag, range_err;

    always #2 clk = ~clk;

    hunt_tcu_top dut (
        .clk(clk), .rst_n(rst_n),
        .mode_sel(mode_sel),
        .x_raw(x_raw), .y_raw(y_raw),
        .res_a(res_a), .res_b(res_b),
        .overflow_flag(overflow_flag),
        .range_err(range_err)
    );
// Bloque V2
    task automatic apply_vec(
        input logic        [1:0]  m,
        input logic signed [31:0] x,
        input logic signed [31:0] y,
        input logic               exp_err
    );
        mode_sel = m;
        x_raw    = x;
        y_raw    = y;
        @(posedge clk);
        #1;
        if (range_err !== exp_err)
            $fatal(1, "range_err mismatch mode=%0d", m);
    endtask
// Bloque V3
    initial begin
        mode_sel = 2'b00; x_raw = 0; y_raw = 0;
        repeat (2) @(posedge clk);
        rst_n = 1'b1;
        apply_vec(2'b00, 32'sd0,          32'sd0,          1'b0);
        apply_vec(2'b00, 32'sd536870912,  32'sd0,          1'b0);
        apply_vec(2'b01, 32'sd0,          32'sd0,          1'b1);
        apply_vec(2'b01, 32'sd1073741824, 32'sd1073741824, 1'b0);
        apply_vec(2'b10, 32'sd536870912,  32'sd0,          1'b0);
        apply_vec(2'b11, 32'sd536870912,  32'sd0,          1'b0);
        $display("tb_hunt_tcu PASS");
        $finish;
    end
endmodule
